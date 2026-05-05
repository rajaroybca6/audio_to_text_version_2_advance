# 🎙️ Audio to Text Converter

Convert large audio files to text locally using **faster-whisper** — no GPU needed.

## 🚀 Quick Start

### 1. Install dependencies
```bash
pip install -r requirements.txt
```

### 2. Install ffmpeg (required by pydub)
```bash
# Ubuntu / Debian
sudo apt install ffmpeg

# macOS
brew install ffmpeg

# Windows → https://ffmpeg.org/download.html
```

### 3. Run the app
```bash
streamlit run app.py
```

---

## 📁 Project Structure

```
audio_to_text_app/
├── app.py                  # Home page
├── requirements.txt        # Python dependencies
├── README.md
├── .streamlit/
│   └── config.toml         # Streamlit config (upload size, theme)
├── pages/
│   ├── 1_transcribe.py     # Main transcription page
│   ├── 2_history.py        # Saved transcript history
│   └── 3_settings.py       # Default settings
├── utils/
│   ├── __init__.py
│   ├── transcriber.py      # Whisper model loading & transcription
│   └── helpers.py          # Formatting, time estimates, settings I/O
└── data/                   # Auto-created at runtime
    ├── history.json        # Saved transcripts
    └── settings.json       # User preferences
```

---

## ⏱️ Speed on CPU (no GPU)

| Model     | 4-Hour Audio (int8) | RAM   |
|-----------|---------------------|-------|
| tiny      | ~15 min             | ~1 GB |
| base ✅   | ~30–45 min          | ~1 GB |
| small     | ~1–1.5 hrs          | ~2 GB |
| medium    | ~2–3 hrs            | ~4 GB |
| large-v2  | ~4–5 hrs            | ~10 GB|

**Recommended:** `base` model + `int8` compute type

---

## 💡 Tips
- Pre-convert audio to mono 16kHz for faster processing:
  ```bash
  ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav
  ```
- Use chunk size of **15 minutes** for large files
- All processing is **100% local** — no data sent anywhere
