#!/usr/bin/env python3
"""Create a timestamped evidence bundle from a local video file."""

from __future__ import annotations

import argparse
import json
import math
import os
import re
import shlex
import shutil
import subprocess
import sys
from array import array
from pathlib import Path
from typing import Any


def run(cmd: list[str], *, capture: bool = False) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        cmd,
        check=True,
        text=True,
        stdout=subprocess.PIPE if capture else None,
        stderr=subprocess.PIPE if capture else None,
    )


def have(name: str) -> bool:
    return shutil.which(name) is not None


def timecode(seconds: float | None) -> str:
    if seconds is None or math.isnan(seconds):
        return "00:00:00.000"
    millis = int(round(seconds * 1000))
    ms = millis % 1000
    total = millis // 1000
    s = total % 60
    m = (total // 60) % 60
    h = total // 3600
    return f"{h:02d}:{m:02d}:{s:02d}.{ms:03d}"


def parse_fraction(value: str | None) -> float | None:
    if not value or value == "0/0":
        return None
    if "/" in value:
        a, b = value.split("/", 1)
        try:
            denom = float(b)
            return float(a) / denom if denom else None
        except ValueError:
            return None
    try:
        return float(value)
    except ValueError:
        return None


def ffprobe(video: Path) -> dict[str, Any]:
    proc = run(
        [
            "ffprobe",
            "-v",
            "error",
            "-print_format",
            "json",
            "-show_format",
            "-show_streams",
            str(video),
        ],
        capture=True,
    )
    data = json.loads(proc.stdout)
    for stream in data.get("streams", []):
        if stream.get("codec_type") == "video":
            stream["fps"] = parse_fraction(stream.get("avg_frame_rate") or stream.get("r_frame_rate"))
    return data


def video_duration(metadata: dict[str, Any]) -> float | None:
    duration = metadata.get("format", {}).get("duration")
    try:
        return float(duration) if duration is not None else None
    except ValueError:
        return None


def first_video_stream(metadata: dict[str, Any]) -> dict[str, Any]:
    for stream in metadata.get("streams", []):
        if stream.get("codec_type") == "video":
            return stream
    return {}


def emit(events: list[dict[str, Any]], t: float, event_type: str, source: str | None = None, **data: Any) -> None:
    event: dict[str, Any] = {
        "t": round(float(t), 3),
        "timecode": timecode(float(t)),
        "type": event_type,
        "data": data,
    }
    if source:
        event["source"] = source
    events.append(event)


def extract_sample_frames(video: Path, frames_dir: Path, interval: float, max_width: int) -> list[tuple[float, Path]]:
    pattern = frames_dir / "sample_%06d.jpg"
    vf = f"fps=1/{interval},scale=min({max_width}\\,iw):-2"
    run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-i", str(video), "-vf", vf, str(pattern)])
    frames = sorted(frames_dir.glob("sample_*.jpg"))
    return [((idx * interval), frame) for idx, frame in enumerate(frames)]


def extract_scene_frames(video: Path, frames_dir: Path, threshold: float, max_width: int) -> list[tuple[float, Path]]:
    pattern = frames_dir / "scene_%06d.jpg"
    vf = f"select=gt(scene\\,{threshold}),showinfo,scale=min({max_width}\\,iw):-2"
    proc = subprocess.run(
        ["ffmpeg", "-hide_banner", "-y", "-i", str(video), "-vf", vf, "-fps_mode", "vfr", str(pattern)],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode != 0:
        if "Nothing was written into output file" in proc.stderr or "No filtered frames" in proc.stderr:
            return []
        raise subprocess.CalledProcessError(proc.returncode, proc.args, proc.stdout, proc.stderr)

    times: list[float] = []
    for match in re.finditer(r"pts_time:([0-9]+(?:\.[0-9]+)?)", proc.stderr):
        times.append(float(match.group(1)))
    frames = sorted(frames_dir.glob("scene_*.jpg"))
    pairs: list[tuple[float, Path]] = []
    for idx, frame in enumerate(frames):
        pairs.append((times[idx] if idx < len(times) else 0.0, frame))
    return pairs


def extract_audio_wav(video: Path, output_dir: Path) -> tuple[Path | None, str | None]:
    audio_path = output_dir / "audio.wav"
    proc = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-i",
            str(video),
            "-vn",
            "-ac",
            "1",
            "-ar",
            "16000",
            str(audio_path),
        ],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode == 0 and audio_path.exists():
        return audio_path, None
    return None, "audio extraction failed or no audio stream was found."


def analyze_audio_levels(
    video: Path,
    output_dir: Path,
    window_seconds: float,
    change_db: float,
    duration_seconds: float | None,
    min_db: float = -70.0,
) -> tuple[list[dict[str, Any]], Path | None, str | None]:
    sample_rate = 16000
    proc = subprocess.run(
        [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            str(video),
            "-vn",
            "-ac",
            "1",
            "-ar",
            str(sample_rate),
            "-f",
            "s16le",
            "-",
        ],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    if proc.returncode != 0 or not proc.stdout:
        return [], None, "audio analysis failed or no audio stream was found."

    samples = array("h")
    samples.frombytes(proc.stdout)
    if sys.byteorder != "little":
        samples.byteswap()

    window_size = max(1, int(sample_rate * window_seconds))
    levels: list[dict[str, Any]] = []
    for start in range(0, len(samples), window_size):
        chunk = samples[start : start + window_size]
        if not chunk:
            continue
        square_sum = sum(float(value) * float(value) for value in chunk)
        rms = math.sqrt(square_sum / len(chunk))
        dbfs = 20.0 * math.log10(rms / 32768.0) if rms > 0 else min_db
        dbfs = max(min_db, dbfs)
        t = start / sample_rate
        levels.append({"t": round(t, 3), "timecode": timecode(t), "dbfs": round(dbfs, 2)})

    levels_path = output_dir / "audio_levels.json"
    levels_path.write_text(json.dumps(levels, indent=2), encoding="utf-8")

    events: list[dict[str, Any]] = []
    previous: dict[str, Any] | None = None
    for level in levels:
        if previous is not None:
            delta = float(level["dbfs"]) - float(previous["dbfs"])
            if abs(delta) >= change_db:
                near_media_end = duration_seconds is not None and float(level["t"]) >= duration_seconds - (window_seconds / 2)
                if near_media_end and float(level["dbfs"]) <= min_db:
                    previous = level
                    continue
                direction = "increase" if delta > 0 else "decrease"
                events.append(
                    {
                        "t": level["t"],
                        "timecode": level["timecode"],
                        "type": "audio.volume_change",
                        "source": relative(levels_path, output_dir),
                        "data": {
                            "from_dbfs": previous["dbfs"],
                            "to_dbfs": level["dbfs"],
                            "delta_db": round(delta, 2),
                            "direction": direction,
                            "window_seconds": window_seconds,
                        },
                    }
                )
        previous = level

    return events, levels_path, None


def run_ocr(frame: Path) -> str:
    proc = subprocess.run(
        ["tesseract", str(frame), "stdout", "--psm", "6"],
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
    )
    if proc.returncode != 0:
        return ""
    return "\n".join(line.strip() for line in proc.stdout.splitlines() if line.strip())


def caption_time(seconds: float, separator: str) -> str:
    millis = int(round(max(0.0, seconds) * 1000))
    ms = millis % 1000
    total = millis // 1000
    s = total % 60
    m = (total // 60) % 60
    h = total // 3600
    return f"{h:02d}:{m:02d}:{s:02d}{separator}{ms:03d}"


def parse_asr_time(value: Any) -> float | None:
    if value is None:
        return None
    if isinstance(value, (int, float)):
        return float(value) / 1000.0 if value > 10000 else float(value)
    text = str(value).strip()
    if not text:
        return None
    parts = text.replace(",", ".").split(":")
    try:
        if len(parts) == 3:
            return int(parts[0]) * 3600 + int(parts[1]) * 60 + float(parts[2])
        if len(parts) == 2:
            return int(parts[0]) * 60 + float(parts[1])
        return float(parts[0])
    except ValueError:
        return None


def parse_asr_json(path: Path) -> tuple[list[dict[str, Any]], str | None, str]:
    data = json.loads(path.read_text(encoding="utf-8", errors="replace"))
    language = data.get("language")
    if not language and isinstance(data.get("result"), dict):
        language = data["result"].get("language")

    raw_segments = data.get("segments")
    if raw_segments is None:
        raw_segments = data.get("transcription")
    if raw_segments is None and isinstance(data.get("results"), dict):
        raw_segments = data["results"].get("segments")
    if raw_segments is None:
        raw_segments = []

    segments: list[dict[str, Any]] = []
    for item in raw_segments:
        if not isinstance(item, dict):
            continue
        text = str(item.get("text", "")).strip()
        timestamps = item.get("timestamps") if isinstance(item.get("timestamps"), dict) else {}
        offsets = item.get("offsets") if isinstance(item.get("offsets"), dict) else {}
        start = parse_asr_time(item.get("start"))
        end = parse_asr_time(item.get("end"))
        if start is None:
            start = parse_asr_time(timestamps.get("from") or offsets.get("from"))
        if end is None:
            end = parse_asr_time(timestamps.get("to") or offsets.get("to"))
        if start is None:
            continue
        if end is None or end <= start:
            end = start + max(0.5, len(text) / 16.0)
        if text:
            segments.append({"start": round(start, 3), "end": round(end, 3), "text": text})

    full_text = str(data.get("text", "")).strip()
    return segments, language, full_text


def write_transcript_outputs(
    output_dir: Path,
    segments: list[dict[str, Any]],
    caption_format: str,
) -> dict[str, Path]:
    outputs: dict[str, Path] = {}
    transcript_path = output_dir / "transcript.txt"
    transcript_lines = [
        f"[{timecode(segment['start'])} -> {timecode(segment['end'])}] {segment['text']}"
        for segment in segments
    ]
    transcript_path.write_text("\n".join(transcript_lines) + ("\n" if transcript_lines else ""), encoding="utf-8")
    outputs["transcript"] = transcript_path

    if caption_format in {"srt", "both"}:
        srt_path = output_dir / "captions.srt"
        lines: list[str] = []
        for index, segment in enumerate(segments, start=1):
            lines.extend(
                [
                    str(index),
                    f"{caption_time(segment['start'], ',')} --> {caption_time(segment['end'], ',')}",
                    segment["text"],
                    "",
                ]
            )
        srt_path.write_text("\n".join(lines), encoding="utf-8")
        outputs["srt"] = srt_path

    if caption_format in {"vtt", "both"}:
        vtt_path = output_dir / "captions.vtt"
        lines = ["WEBVTT", ""]
        for segment in segments:
            lines.extend(
                [
                    f"{caption_time(segment['start'], '.')} --> {caption_time(segment['end'], '.')}",
                    segment["text"],
                    "",
                ]
            )
        vtt_path.write_text("\n".join(lines), encoding="utf-8")
        outputs["vtt"] = vtt_path

    return outputs


def select_asr_provider(requested: str) -> str | None:
    if requested == "off":
        return None
    if requested == "auto":
        if have("whisper"):
            return "whisper"
        if have("whisper-cli"):
            return "whisper-cpp"
        return None
    return requested


def run_asr(
    audio_path: Path,
    output_dir: Path,
    provider: str,
    language: str,
    model: str,
    task: str,
    caption_format: str,
) -> tuple[list[dict[str, Any]], dict[str, Path], str | None, str | None]:
    asr_dir = output_dir / "asr"
    asr_dir.mkdir(parents=True, exist_ok=True)

    if provider == "whisper":
        cmd = [
            "whisper",
            str(audio_path),
            "--model",
            model,
            "--output_dir",
            str(asr_dir),
            "--output_format",
            "json",
            "--task",
            task,
            "--fp16",
            "False",
            "--verbose",
            "False",
        ]
        if language != "auto":
            cmd.extend(["--language", language])
    elif provider == "whisper-cpp":
        if not model:
            return [], {}, None, "whisper-cpp ASR requires --asr-model pointing to a model file."
        cmd = [
            "whisper-cli",
            "-m",
            model,
            "-f",
            str(audio_path),
            "-oj",
            "-of",
            str(asr_dir / "audio"),
        ]
        if language != "auto":
            cmd.extend(["-l", language])
    else:
        return [], {}, None, f"unsupported ASR provider: {provider}"

    proc = subprocess.run(cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if proc.returncode != 0:
        detail = (proc.stderr or proc.stdout).strip().splitlines()[-1:] or ["unknown ASR error"]
        return [], {}, None, f"ASR failed with {provider}: {detail[0]}"

    json_candidates = sorted(asr_dir.glob("*.json"), key=lambda path: path.stat().st_mtime, reverse=True)
    if not json_candidates:
        return [], {}, None, f"ASR provider {provider} did not produce JSON output."

    raw_json = json_candidates[0]
    segments, detected_language, full_text = parse_asr_json(raw_json)
    if not segments and full_text:
        segments = [{"start": 0.0, "end": max(1.0, len(full_text) / 16.0), "text": full_text}]
    if not segments:
        return [], {"asr_json": raw_json}, detected_language, f"ASR provider {provider} produced no transcript segments."

    outputs = write_transcript_outputs(output_dir, segments, caption_format)
    outputs["asr_json"] = raw_json
    return segments, outputs, detected_language, None


def load_transcript(path: Path) -> list[tuple[float, str]]:
    segments: list[tuple[float, str]] = []
    timestamp_re = re.compile(r"^\s*(?:(\d{1,2}):)?(\d{1,2}):(\d{2})(?:[.,](\d{1,3}))?\s+(.+)$")
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        stripped = line.strip()
        if not stripped:
            continue
        match = timestamp_re.match(stripped)
        if match:
            h = int(match.group(1) or 0)
            m = int(match.group(2))
            s = int(match.group(3))
            ms = int((match.group(4) or "0").ljust(3, "0")[:3])
            segments.append((h * 3600 + m * 60 + s + ms / 1000, match.group(5).strip()))
        else:
            segments.append((0.0, stripped))
    return segments


def relative(path: Path, root: Path) -> str:
    return os.path.relpath(path, root)


def event_counts(events: list[dict[str, Any]], start: float, end: float) -> dict[str, int]:
    counts: dict[str, int] = {}
    for event in events:
        t = float(event.get("t", 0.0))
        if start <= t < end or (math.isclose(t, end) and not math.isclose(start, end)):
            event_type = str(event.get("type", "unknown"))
            counts[event_type] = counts.get(event_type, 0) + 1
    return counts


def chapter_boundary_candidates(events: list[dict[str, Any]], duration: float) -> list[float]:
    candidates: set[float] = set()
    for event in events:
        event_type = event.get("type")
        data = event.get("data", {})
        t = float(event.get("t", 0.0))
        if event_type in {"frame.scene_change", "audio.volume_change"} and 0.0 < t < duration:
            candidates.add(round(t, 3))
        if event_type == "transcript.segment":
            end = data.get("end")
            if isinstance(end, (int, float)) and 0.0 < float(end) < duration:
                candidates.add(round(float(end), 3))
    return sorted(candidates)


def build_chapters(
    events: list[dict[str, Any]],
    duration: float | None,
    mode: str,
    chunk_seconds: float,
    chunk_overlap: float,
    chunk_min_seconds: float,
    chunk_snap_window: float,
) -> list[dict[str, Any]]:
    if mode == "off" or duration is None or duration <= 0.0:
        return []

    boundaries = [0.0]
    candidates = chapter_boundary_candidates(events, duration) if mode == "event" else []
    target = chunk_seconds
    while target < duration:
        boundary = target
        if mode == "event" and candidates:
            valid = [c for c in candidates if boundaries[-1] + chunk_min_seconds <= c <= duration - chunk_min_seconds]
            if valid:
                nearest = min(valid, key=lambda candidate: abs(candidate - target))
                if abs(nearest - target) <= chunk_snap_window:
                    boundary = nearest
        if boundary <= boundaries[-1] + chunk_min_seconds:
            boundary = min(boundaries[-1] + chunk_seconds, duration)
        if boundary >= duration:
            break
        boundaries.append(round(boundary, 3))
        target = boundary + chunk_seconds

    if not math.isclose(boundaries[-1], duration):
        boundaries.append(round(duration, 3))

    chapters: list[dict[str, Any]] = []
    last_index = len(boundaries) - 2
    for index, (start, end) in enumerate(zip(boundaries, boundaries[1:])):
        if end <= start:
            continue
        clip_start = start if index == 0 else max(0.0, start - chunk_overlap)
        clip_end = end if index == last_index else min(duration, end + chunk_overlap)
        chapter = {
            "index": index,
            "start": round(start, 3),
            "end": round(end, 3),
            "duration": round(end - start, 3),
            "timecode_start": timecode(start),
            "timecode_end": timecode(end),
            "clip_start": round(clip_start, 3),
            "clip_end": round(clip_end, 3),
            "clip_duration": round(clip_end - clip_start, 3),
            "clip_timecode_start": timecode(clip_start),
            "clip_timecode_end": timecode(clip_end),
            "event_counts": event_counts(events, start, end),
        }
        chapters.append(chapter)
    return chapters


def write_chapters(
    path: Path,
    chapters: list[dict[str, Any]],
    *,
    mode: str,
    chunk_seconds: float,
    chunk_overlap: float,
    chunk_min_seconds: float,
    chunk_snap_window: float,
) -> None:
    payload = {
        "mode": mode,
        "chunk_seconds": chunk_seconds,
        "chunk_overlap": chunk_overlap,
        "chunk_min_seconds": chunk_min_seconds,
        "chunk_snap_window": chunk_snap_window,
        "chapter_count": len(chapters),
        "chapters": chapters,
    }
    path.write_text(json.dumps(payload, indent=2, ensure_ascii=False), encoding="utf-8")


def extract_chapter_clips(video: Path, output_dir: Path, chapters: list[dict[str, Any]]) -> list[str]:
    warnings: list[str] = []
    chunks_dir = output_dir / "chunks"
    chunks_dir.mkdir(parents=True, exist_ok=True)
    for chapter in chapters:
        out = chunks_dir / f"chapter_{chapter['index']:03d}.mp4"
        copy_cmd = [
            "ffmpeg",
            "-hide_banner",
            "-loglevel",
            "error",
            "-y",
            "-ss",
            str(chapter["clip_start"]),
            "-to",
            str(chapter["clip_end"]),
            "-i",
            str(video),
            "-map",
            "0",
            "-c",
            "copy",
            "-avoid_negative_ts",
            "make_zero",
            str(out),
        ]
        proc = subprocess.run(copy_cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc.returncode != 0:
            reencode_cmd = [
                "ffmpeg",
                "-hide_banner",
                "-loglevel",
                "error",
                "-y",
                "-ss",
                str(chapter["clip_start"]),
                "-to",
                str(chapter["clip_end"]),
                "-i",
                str(video),
                "-map",
                "0",
                "-c:v",
                "libx264",
                "-preset",
                "veryfast",
                "-crf",
                "23",
                "-c:a",
                "aac",
                "-b:a",
                "128k",
                str(out),
            ]
            proc = subprocess.run(reencode_cmd, text=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        if proc.returncode == 0 and out.exists():
            chapter["chunk_path"] = relative(out, output_dir)
        else:
            detail = (proc.stderr or proc.stdout).strip().splitlines()[-1:] or ["unknown ffmpeg error"]
            warnings.append(f"chapter {chapter['index']:03d} clip extraction failed: {detail[0]}")
    return warnings


def shell_join(parts: list[str | Path]) -> str:
    return " ".join(shlex.quote(str(part)) for part in parts)


def write_parallel_plan(
    path: Path,
    video: Path,
    output_dir: Path,
    chapters: list[dict[str, Any]],
    args: argparse.Namespace,
) -> None:
    script = Path(__file__).resolve()
    lines = [
        "# Parallel Video Understanding Plan",
        "",
        f"- Source: `{video}`",
        f"- Chapters: {len(chapters)}",
        f"- Strategy: `{args.chapterize}` chunks around {args.chunk_seconds:g}s with {args.chunk_overlap:g}s overlap",
        "",
        "Run each chapter as an independent understanding job, then merge chapter summaries by timestamp. Use the overlap only for context; when merging, prefer events inside the chapter start/end window.",
        "",
    ]
    if not any("chunk_path" in chapter for chapter in chapters):
        lines.extend(
            [
                "No physical chunks were extracted. Re-run the index pass with `--extract-chunks`, or create clips from the chapter `clip_start`/`clip_end` values in `chapters.json` before running these commands.",
                "",
            ]
        )

    for chapter in chapters:
        chapter_id = f"chapter_{chapter['index']:03d}"
        run_output = output_dir / "chapter_runs" / chapter_id
        input_path = output_dir / chapter["chunk_path"] if chapter.get("chunk_path") else output_dir / "chunks" / f"{chapter_id}.mp4"
        command: list[str | Path] = [
            "python3",
            script,
            input_path,
            "--output",
            run_output,
            "--sample-interval",
            str(args.sample_interval),
            "--scene-threshold",
            str(args.scene_threshold),
            "--max-width",
            str(args.max_width),
            "--ocr",
            args.ocr,
            "--ocr-limit",
            str(args.ocr_limit),
            "--asr",
            args.asr,
            "--asr-language",
            args.asr_language,
            "--asr-model",
            args.asr_model,
            "--asr-task",
            args.asr_task,
            "--caption-format",
            args.caption_format,
        ]
        if args.extract_audio:
            command.append("--extract-audio")
        if args.analyze_audio:
            command.extend(
                [
                    "--analyze-audio",
                    "--audio-window",
                    str(args.audio_window),
                    "--audio-change-db",
                    str(args.audio_change_db),
                ]
            )
        lines.extend(
            [
                f"## {chapter_id}",
                "",
                f"- Chapter window: `{chapter['timecode_start']} -> {chapter['timecode_end']}`",
                f"- Clip window: `{chapter['clip_timecode_start']} -> {chapter['clip_timecode_end']}`",
                f"- Input: `{input_path}`",
                "",
                "```bash",
                shell_join(command),
                "```",
                "",
            ]
        )

    lines.extend(
        [
            "## Merge Pass",
            "",
            "Combine `chapter_runs/*/timeline.md`, `events.jsonl`, `transcript.txt`, and selected frames. Start with a one-paragraph chapter summary per chunk, then answer the user's original question with timestamped evidence and note cross-chapter transitions.",
        ]
    )
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_jsonl(path: Path, events: list[dict[str, Any]]) -> None:
    with path.open("w", encoding="utf-8") as handle:
        for event in sorted(events, key=lambda item: (item["t"], item["type"], item.get("source", ""))):
            handle.write(json.dumps(event, ensure_ascii=False) + "\n")


def write_timeline(path: Path, events: list[dict[str, Any]]) -> None:
    lines = ["# Video Timeline", ""]
    for event in sorted(events, key=lambda item: (item["t"], item["type"], item.get("source", ""))):
        kind = event["type"]
        if kind not in {
            "frame.sample",
            "frame.scene_change",
            "audio.extracted",
            "audio.levels",
            "audio.volume_change",
            "asr.transcript",
            "caption.generated",
            "ocr.text",
            "transcript.segment",
            "chapter.index",
            "chapter.segment",
            "parallel.plan",
            "extractor.warning",
        }:
            continue
        source = f" `{event['source']}`" if "source" in event else ""
        if kind == "ocr.text":
            text = event["data"].get("text", "").replace("\n", " / ")
            lines.append(f"- {event['timecode']} `{kind}`{source}: {text[:240]}")
        elif kind == "asr.transcript":
            data = event["data"]
            lines.append(
                f"- {event['timecode']} `{kind}`{source}: "
                f"{data.get('provider')} language={data.get('language') or 'unknown'} "
                f"segments={data.get('segment_count')}"
            )
        elif kind == "caption.generated":
            data = event["data"]
            lines.append(f"- {event['timecode']} `{kind}`{source}: {data.get('format')}")
        elif kind == "audio.volume_change":
            data = event["data"]
            lines.append(
                f"- {event['timecode']} `{kind}`{source}: "
                f"{data.get('direction')} {data.get('delta_db')} dB "
                f"({data.get('from_dbfs')} -> {data.get('to_dbfs')} dBFS)"
            )
        elif kind == "transcript.segment":
            text = event["data"].get("text", "")
            end = event["data"].get("end_timecode")
            suffix = f" -> {end}" if end else ""
            lines.append(f"- {event['timecode']}{suffix} `{kind}`: {text[:240]}")
        elif kind == "chapter.index":
            data = event["data"]
            lines.append(
                f"- {event['timecode']} `{kind}`{source}: "
                f"{data.get('mode')} chapters={data.get('chapter_count')} "
                f"chunk={data.get('chunk_seconds')}s overlap={data.get('chunk_overlap')}s"
            )
        elif kind == "chapter.segment":
            data = event["data"]
            end = data.get("timecode_end")
            suffix = f" -> {end}" if end else ""
            lines.append(
                f"- {event['timecode']}{suffix} `{kind}`{source}: "
                f"index={data.get('index')} clip={data.get('clip_timecode_start')} -> {data.get('clip_timecode_end')}"
            )
        elif kind == "parallel.plan":
            lines.append(f"- {event['timecode']} `{kind}`{source}: chapter worker commands")
        elif kind == "extractor.warning":
            lines.append(f"- {event['timecode']} `{kind}`: {event['data'].get('message', '')}")
        else:
            lines.append(f"- {event['timecode']} `{kind}`{source}")
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Create a timestamped evidence bundle from a video.")
    parser.add_argument("video", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--sample-interval", type=float, default=5.0)
    parser.add_argument("--scene-threshold", type=float, default=0.35)
    parser.add_argument("--max-width", type=int, default=1280)
    parser.add_argument("--ocr", choices=["auto", "off", "on"], default="auto")
    parser.add_argument("--ocr-limit", type=int, default=120, help="Maximum frames to OCR.")
    parser.add_argument("--transcript", type=Path)
    parser.add_argument("--extract-audio", action="store_true", help="Write mono 16 kHz audio.wav for ASR.")
    parser.add_argument("--analyze-audio", action="store_true", help="Detect sudden audio volume changes.")
    parser.add_argument("--audio-window", type=float, default=0.5, help="Audio RMS window size in seconds.")
    parser.add_argument("--audio-change-db", type=float, default=8.0, help="dB delta threshold for volume-change events.")
    parser.add_argument("--asr", choices=["off", "auto", "whisper", "whisper-cpp"], default="off")
    parser.add_argument("--asr-language", default="auto", help="Language code/name, or auto for Whisper detection.")
    parser.add_argument("--asr-model", default="base", help="Whisper model name, or whisper.cpp model path.")
    parser.add_argument("--asr-task", choices=["transcribe", "translate"], default="transcribe")
    parser.add_argument("--caption-format", choices=["none", "srt", "vtt", "both"], default="both")
    parser.add_argument("--chapterize", choices=["off", "fixed", "event"], default="off")
    parser.add_argument("--chunk-seconds", type=float, default=600.0, help="Target chapter size for long videos.")
    parser.add_argument("--chunk-overlap", type=float, default=0.0, help="Seconds of clip overlap on both sides.")
    parser.add_argument("--chunk-min-seconds", type=float, default=30.0, help="Minimum chapter length when snapping boundaries.")
    parser.add_argument("--chunk-snap-window", type=float, default=45.0, help="Snap fixed targets to nearby scene/audio/transcript boundaries.")
    parser.add_argument("--extract-chunks", action="store_true", help="Write chapter clips under chunks/ for parallel workers.")
    parser.add_argument("--parallel-plan", action="store_true", help="Write parallel_plan.md with per-chapter commands.")
    args = parser.parse_args()

    if not args.video.exists():
        print(f"video not found: {args.video}", file=sys.stderr)
        return 2
    if not have("ffmpeg") or not have("ffprobe"):
        print("ffmpeg and ffprobe are required.", file=sys.stderr)
        return 2
    if args.chunk_seconds <= 0:
        print("--chunk-seconds must be > 0.", file=sys.stderr)
        return 2
    if args.chunk_overlap < 0:
        print("--chunk-overlap must be >= 0.", file=sys.stderr)
        return 2
    if args.chunk_min_seconds < 1:
        print("--chunk-min-seconds must be >= 1.", file=sys.stderr)
        return 2
    if args.chunk_snap_window < 0:
        print("--chunk-snap-window must be >= 0.", file=sys.stderr)
        return 2

    args.output.mkdir(parents=True, exist_ok=True)
    frames_dir = args.output / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    events: list[dict[str, Any]] = []
    metadata = ffprobe(args.video)
    duration = video_duration(metadata)
    stream = first_video_stream(metadata)
    has_video = bool(stream)
    emit(
        events,
        0.0,
        "video.metadata",
        duration_seconds=duration,
        width=stream.get("width"),
        height=stream.get("height"),
        fps=stream.get("fps"),
        codec=stream.get("codec_name"),
        source=str(args.video),
        extraction={
            "sample_interval": args.sample_interval,
            "scene_threshold": args.scene_threshold,
            "max_width": args.max_width,
            "ocr": args.ocr,
            "extract_audio": args.extract_audio,
            "analyze_audio": args.analyze_audio,
            "audio_window": args.audio_window,
            "audio_change_db": args.audio_change_db,
            "asr": args.asr,
            "asr_language": args.asr_language,
            "asr_model": args.asr_model,
            "asr_task": args.asr_task,
            "caption_format": args.caption_format,
            "chapterize": args.chapterize,
            "chunk_seconds": args.chunk_seconds,
            "chunk_overlap": args.chunk_overlap,
            "chunk_min_seconds": args.chunk_min_seconds,
            "chunk_snap_window": args.chunk_snap_window,
            "extract_chunks": args.extract_chunks,
            "parallel_plan": args.parallel_plan,
        },
    )

    samples: list[tuple[float, Path]] = []
    scenes: list[tuple[float, Path]] = []
    if has_video:
        samples = extract_sample_frames(args.video, frames_dir, args.sample_interval, args.max_width)
        for t, frame in samples:
            emit(events, t, "frame.sample", relative(frame, args.output))

        try:
            scenes = extract_scene_frames(args.video, frames_dir, args.scene_threshold, args.max_width)
        except subprocess.CalledProcessError as exc:
            emit(events, 0.0, "extractor.warning", message=f"scene extraction failed: {exc}")
        for t, frame in scenes:
            emit(events, t, "frame.scene_change", relative(frame, args.output))

        ocr_available = have("tesseract")
        if args.ocr == "on" and not ocr_available:
            emit(events, 0.0, "extractor.warning", message="OCR requested but tesseract was not found.")
        if args.ocr != "off" and ocr_available:
            seen: set[Path] = set()
            frame_events = [*samples, *scenes]
            for t, frame in frame_events[: args.ocr_limit]:
                if frame in seen:
                    continue
                seen.add(frame)
                text = run_ocr(frame)
                if text:
                    emit(events, t, "ocr.text", relative(frame, args.output), text=text)
        elif args.ocr == "auto":
            emit(events, 0.0, "extractor.warning", message="tesseract not found; OCR skipped.")
    else:
        emit(events, 0.0, "extractor.warning", message="no video stream found; frame and scene extraction skipped.")

    if args.transcript:
        if args.transcript.exists():
            for t, text in load_transcript(args.transcript):
                emit(events, t, "transcript.segment", text=text)
        else:
            emit(events, 0.0, "extractor.warning", message=f"transcript not found: {args.transcript}")

    asr_provider = select_asr_provider(args.asr)
    audio_path: Path | None = None
    if args.extract_audio or asr_provider:
        audio_path, warning = extract_audio_wav(args.video, args.output)
        if audio_path:
            emit(events, 0.0, "audio.extracted", relative(audio_path, args.output), sample_rate=16000, channels=1)
        else:
            emit(events, 0.0, "extractor.warning", message=warning or "audio extraction failed.")

    if args.asr != "off":
        if not asr_provider:
            emit(events, 0.0, "extractor.warning", message="ASR requested but no supported ASR command was found.")
        elif audio_path:
            segments, outputs, detected_language, warning = run_asr(
                audio_path,
                args.output,
                asr_provider,
                args.asr_language,
                args.asr_model,
                args.asr_task,
                args.caption_format,
            )
            language = detected_language or (None if args.asr_language == "auto" else args.asr_language)
            if outputs.get("asr_json"):
                emit(
                    events,
                    0.0,
                    "asr.transcript",
                    relative(outputs["asr_json"], args.output),
                    provider=asr_provider,
                    model=args.asr_model,
                    task=args.asr_task,
                    language=language,
                    segment_count=len(segments),
                )
            for key in ("transcript", "srt", "vtt"):
                if outputs.get(key):
                    event_type = "asr.transcript" if key == "transcript" else "caption.generated"
                    emit(
                        events,
                        0.0,
                        event_type,
                        relative(outputs[key], args.output),
                        provider=asr_provider,
                        language=language,
                        format=key,
                        segment_count=len(segments),
                    )
            for segment in segments:
                emit(
                    events,
                    float(segment["start"]),
                    "transcript.segment",
                    text=segment["text"],
                    end=round(float(segment["end"]), 3),
                    end_timecode=timecode(float(segment["end"])),
                    language=language,
                    provider=asr_provider,
                    source="asr",
                )
            if warning:
                emit(events, 0.0, "extractor.warning", message=warning)

    if args.analyze_audio:
        audio_events, levels_path, warning = analyze_audio_levels(
            args.video,
            args.output,
            args.audio_window,
            args.audio_change_db,
            duration,
        )
        if levels_path:
            emit(
                events,
                0.0,
                "audio.levels",
                relative(levels_path, args.output),
                window_seconds=args.audio_window,
                change_threshold_db=args.audio_change_db,
            )
        if warning:
            emit(events, 0.0, "extractor.warning", message=warning)
        events.extend(audio_events)

    if args.chapterize != "off":
        chapters = build_chapters(
            events,
            duration,
            args.chapterize,
            args.chunk_seconds,
            args.chunk_overlap,
            args.chunk_min_seconds,
            args.chunk_snap_window,
        )
        if chapters:
            chapters_path = args.output / "chapters.json"
            if args.extract_chunks:
                for warning in extract_chapter_clips(args.video, args.output, chapters):
                    emit(events, 0.0, "extractor.warning", message=warning)
            write_chapters(
                chapters_path,
                chapters,
                mode=args.chapterize,
                chunk_seconds=args.chunk_seconds,
                chunk_overlap=args.chunk_overlap,
                chunk_min_seconds=args.chunk_min_seconds,
                chunk_snap_window=args.chunk_snap_window,
            )
            emit(
                events,
                0.0,
                "chapter.index",
                relative(chapters_path, args.output),
                mode=args.chapterize,
                chunk_seconds=args.chunk_seconds,
                chunk_overlap=args.chunk_overlap,
                chapter_count=len(chapters),
            )
            for chapter in chapters:
                source = chapter.get("chunk_path")
                emit(
                    events,
                    float(chapter["start"]),
                    "chapter.segment",
                    source,
                    index=chapter["index"],
                    start=chapter["start"],
                    end=chapter["end"],
                    duration=chapter["duration"],
                    timecode_start=chapter["timecode_start"],
                    timecode_end=chapter["timecode_end"],
                    clip_start=chapter["clip_start"],
                    clip_end=chapter["clip_end"],
                    clip_duration=chapter["clip_duration"],
                    clip_timecode_start=chapter["clip_timecode_start"],
                    clip_timecode_end=chapter["clip_timecode_end"],
                    event_counts=chapter["event_counts"],
                )
            if args.parallel_plan:
                plan_path = args.output / "parallel_plan.md"
                write_parallel_plan(plan_path, args.video, args.output, chapters, args)
                emit(events, 0.0, "parallel.plan", relative(plan_path, args.output), chapter_count=len(chapters))
        else:
            emit(events, 0.0, "extractor.warning", message="chapterization requested but duration is unavailable.")
    elif args.extract_chunks or args.parallel_plan:
        emit(
            events,
            0.0,
            "extractor.warning",
            message="--extract-chunks or --parallel-plan was requested, but --chapterize is off.",
        )

    (args.output / "metadata.json").write_text(json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8")
    write_jsonl(args.output / "events.jsonl", events)
    write_timeline(args.output / "timeline.md", events)

    print(args.output)
    print(f"events: {len(events)}")
    print(f"frames: {len(list(frames_dir.glob('*.jpg')))}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
