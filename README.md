# Facebook Video Transcript Generator

A Python-based tool to extract transcripts from Facebook videos using `yt-dlp` for downloading and OpenAI's `Whisper` for transcription.

## Features
- Download Facebook videos (public) or extract audio directly.
- Transcribe audio to text using OpenAI Whisper.
- Supports multiple output formats (Text, JSON).

## Requirements
- Python 3.8+
- `ffmpeg`
- `yt-dlp`
- `openai-whisper`

## Installation
```bash
pip install yt-dlp openai-whisper
# Ensure ffmpeg is installed on your system
```

## Usage
```bash
python main.py --url "FACEBOOK_VIDEO_URL"
```
