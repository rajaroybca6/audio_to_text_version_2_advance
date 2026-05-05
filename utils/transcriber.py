import streamlit as st
from faster_whisper import WhisperModel
from pydub import AudioSegment


@st.cache_resource(show_spinner=False)
def load_model(size: str, compute: str) -> WhisperModel:
    """Load and cache the faster-whisper model."""
    return WhisperModel(size, device="cpu", compute_type=compute)


def split_audio(audio: AudioSegment, chunk_ms: int) -> list:
    """Split AudioSegment into equal-sized chunks."""
    return [audio[i : i + chunk_ms] for i in range(0, len(audio), chunk_ms)]


def transcribe_chunk(path: str, model: WhisperModel, lang_code: str | None) -> str:
    """Transcribe a single audio file and return the text."""
    kwargs = {"beam_size": 5}
    if lang_code:
        kwargs["language"] = lang_code
    segments, _ = model.transcribe(path, **kwargs)
    return " ".join(seg.text.strip() for seg in segments)


def transcribe_with_language(path: str, model: WhisperModel, lang_code: str | None) -> tuple[str, str | None]:
    """Transcribe audio and return (text, detected_language_code)."""
    kwargs = {"beam_size": 5}
    if lang_code:
        kwargs["language"] = lang_code
    segments, info = model.transcribe(path, **kwargs)
    text = " ".join(seg.text.strip() for seg in segments)
    detected = info.language if info else lang_code
    return text, detected
