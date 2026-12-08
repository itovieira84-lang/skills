# Video Understanding Skill

Agent skill for grounding video analysis in timestamped evidence. It extracts metadata, sampled frames, scene-change frames, audio volume-change events, optional OCR, optional ASR/STT transcripts, caption files, and long-video chapter plans.

## Contents

- `SKILL.md`: agent-facing instructions, trigger description, and workflow guidance.
- `scripts/video_evidence.py`: deterministic extractor for frames, audio events, ASR captions, and long-video chunks.
- `references/evidence_schema.md`: event schema for `events.jsonl`.

The repository intentionally avoids vendor-specific agent metadata. Agents should read `SKILL.md`, run the bundled script, and ground answers in the generated evidence artifacts.

## Tool Requirements

Required:

- Python 3.10+
- `ffmpeg`
- `ffprobe`

Optional:

- `tesseract`: OCR from sampled frames and scene-change frames.
- `whisper`: local ASR/STT and caption generation.
- `whisper-cli`: optional whisper.cpp fallback when Python Whisper is not available.

No API keys or credentials are required by the current implementation. Do not commit `.env`, media files, or generated evidence bundles; `.gitignore` excludes them.

## Install Tools

macOS:

```bash
brew install ffmpeg tesseract
python3 -m pip install -U openai-whisper
```

If you prefer whisper.cpp, install `whisper-cli` separately and pass a model path with `--asr-model`.

## Basic Usage

Run from this repository:

```bash
python3 scripts/video_evidence.py /path/to/video.mp4 \
  --output /tmp/video-evidence \
  --sample-interval 5 \
  --scene-threshold 0.35 \
  --ocr auto
```

Outputs include:

- `metadata.json`
- `events.jsonl`
- `timeline.md`
- `frames/`

## Audio Events

Detect sudden volume changes:

```bash
python3 scripts/video_evidence.py /path/to/video.mp4 \
  --output /tmp/video-evidence \
  --analyze-audio \
  --audio-window 0.5 \
  --audio-change-db 8
```

This writes `audio_levels.json` and emits `audio.volume_change` events.

## ASR, STT, and Captions

Transcribe speech with automatic language detection:

```bash
python3 scripts/video_evidence.py /path/to/video.mp4 \
  --output /tmp/video-evidence \
  --asr auto \
  --asr-language auto \
  --asr-task transcribe \
  --caption-format both
```

This writes:

- `audio.wav`
- `transcript.txt`
- `captions.srt`
- `captions.vtt`
- `asr/*.json`

Use `--asr-task translate` when English translation is preferred over source-language transcription.

## Long Videos

For long videos, first create a global index and chapter plan:

```bash
python3 scripts/video_evidence.py /path/to/long-video.mp4 \
  --output /tmp/video-index \
  --sample-interval 10 \
  --scene-threshold 0.30 \
  --analyze-audio \
  --asr auto \
  --chapterize event \
  --chunk-seconds 600 \
  --chunk-overlap 5 \
  --parallel-plan
```

Add `--extract-chunks` when separate workers should process physical clips:

```bash
python3 scripts/video_evidence.py /path/to/long-video.mp4 \
  --output /tmp/video-index \
  --chapterize event \
  --chunk-seconds 600 \
  --chunk-overlap 5 \
  --extract-chunks \
  --parallel-plan
```

Long-video outputs include:

- `chapters.json`: original-video chapter windows and overlap-expanded clip windows.
- `chunks/`: optional physical chapter clips.
- `parallel_plan.md`: per-chapter worker commands and merge guidance.

## Capability Checklist

Implemented:

- Video metadata via `ffprobe`.
- Regular frame sampling via `ffmpeg`.
- Scene-change keyframes via `ffmpeg` scene detection.
- Sudden audio volume-change detection from RMS dBFS windows.
- Optional audio extraction to mono 16 kHz WAV.
- Optional local ASR/STT via `whisper` or `whisper-cli`.
- Automatic ASR language detection when `--asr-language auto`.
- Caption generation as SRT, VTT, or both.
- Optional OCR via `tesseract`.
- External transcript ingestion.
- Long-video chaptering by fixed duration or nearby event boundaries.
- Optional physical chunk extraction.
- Parallel-understanding plan generation.

Not included:

- Cloud STT providers.
- YouTube downloading.
- Built-in semantic visual model calls; agents should inspect selected extracted frames and evidence artifacts with their own available vision tools.

## License

MIT. See [LICENSE](LICENSE).
