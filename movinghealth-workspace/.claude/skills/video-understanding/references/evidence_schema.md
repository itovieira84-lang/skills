# Video Evidence Schema

Use this reference when reading `events.jsonl` from `scripts/video_evidence.py`.

## Event Shape

Each line is one JSON object:

```json
{
  "t": 12.5,
  "timecode": "00:00:12.500",
  "type": "frame.sample",
  "source": "frames/sample_000004.jpg",
  "data": {}
}
```

- `t`: seconds from video start.
- `timecode`: formatted timestamp.
- `type`: event category.
- `source`: local artifact path when applicable.
- `data`: event-specific fields.

## Event Types

- `video.metadata`: duration, format, video stream dimensions, fps, and codec facts.
- `frame.sample`: regular interval frame, useful for broad coverage.
- `frame.scene_change`: frame selected by ffmpeg scene detection, useful for chaptering.
- `audio.extracted`: mono WAV audio was extracted for downstream ASR or inspection.
- `audio.levels`: per-window dBFS measurements were written to `audio_levels.json`.
- `audio.volume_change`: sudden audio volume change detected between adjacent windows.
- `asr.transcript`: ASR raw JSON or normalized `transcript.txt` was written. Includes provider, model, task, language, and segment count when available.
- `caption.generated`: caption file was written, usually `captions.srt` or `captions.vtt`.
- `ocr.text`: text detected in a frame by Tesseract. Treat as noisy evidence.
- `transcript.segment`: transcript text supplied by the user, an external process, or ASR. ASR segments include `end`, `end_timecode`, `language`, and `provider` when available.
- `chapter.index`: `chapters.json` was written. Includes chaptering mode, target chunk size, overlap, and chapter count.
- `chapter.segment`: one long-video chapter window. Includes chapter start/end, physical clip start/end, duration, overlap-expanded clip duration, and event counts.
- `parallel.plan`: `parallel_plan.md` was written with per-chapter worker commands and merge guidance.
- `extractor.warning`: missing optional tools, failed OCR, or other nonfatal issues.

## Interpretation Notes

- `frame.sample` timestamps are approximate when ffmpeg resamples frames.
- `frame.scene_change` timestamps come from ffmpeg `showinfo` and are usually more meaningful for visual transitions.
- `audio.volume_change` uses RMS dBFS over adjacent windows. It is a signal for cuts, emphasis, silence starts/ends, music drops, or recording glitches, not proof of semantic importance by itself.
- `transcript.segment` from ASR is usually stronger evidence for spoken content than visual inference, but still check for hallucination in noisy audio, music-heavy clips, or unsupported languages.
- `caption.generated` is normalized from ASR segments. Use it for user-facing captions, not as independent evidence beyond the transcript segments.
- `chapter.segment` uses original-video timestamps. If `--chunk-overlap` is used, the physical clip may start before or end after the chapter window; use overlap for context, not for double-counting summary evidence.
- `chapter.index` with `mode=event` means boundaries were snapped toward nearby scene changes, sudden audio changes, or transcript segment ends. It is a pragmatic review boundary, not proof that the story has changed exactly there.
- `parallel.plan` commands process chunk files independently. Merge chapter outputs back against original timestamps, and inspect overlap regions when a sentence, action, or transition crosses a boundary.
- OCR can miss small text, stylized fonts, subtitles, and low-contrast UI. Confirm important text by inspecting the frame.
- Screen recordings do not prove keyboard or mouse input unless the cursor, focus change, visible text entry, or transcript supports it.
- Use scene-change frames to find chapters; use sampled frames to fill gaps between scene changes.

## Long-Video Files

- `chapters.json`: top-level chapter settings plus `chapters[]`. Each chapter includes `start`, `end`, `timecode_start`, `timecode_end`, `clip_start`, `clip_end`, `clip_timecode_start`, `clip_timecode_end`, `event_counts`, and optional `chunk_path`.
- `parallel_plan.md`: ready-to-run commands for processing each chunk into `chapter_runs/chapter_###`.
- `chunks/`: optional clip files created by `--extract-chunks`. Their timestamps are local to the clip, so use `chapters.json` to map clip evidence back to the original video.
