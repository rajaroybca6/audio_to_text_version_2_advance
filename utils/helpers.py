import json
import os

SETTINGS_PATH = "data/settings.json"


def format_duration(ms: int) -> str:
    """Convert milliseconds to HH:MM:SS or MM:SS string."""
    s = ms // 1000
    m, s = divmod(s, 60)
    h, m = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"


def estimate_time(duration_ms: int, model_size: str) -> str:
    """Rough CPU time estimate using faster-whisper int8."""
    duration_min = duration_ms / 60000
    rtf = {
        "tiny":     0.10,
        "base":     0.20,
        "small":    0.45,
        "medium":   1.10,
        "large-v2": 2.20,
    }
    factor  = rtf.get(model_size, 0.20)
    est_min = duration_min * factor
    if est_min < 1:
        return "< 1 minute"
    if est_min < 60:
        return f"~{int(est_min)} minutes"
    return f"~{est_min / 60:.1f} hours"


def get_settings() -> dict:
    """Load saved settings or return defaults."""
    defaults = {
        "model_size":    "base",
        "compute_type":  "int8",
        "language":      "Auto Detect",
        "chunk_minutes": 15,
        "max_upload_mb": 2000,
    }
    if os.path.exists(SETTINGS_PATH):
        with open(SETTINGS_PATH) as f:
            return {**defaults, **json.load(f)}
    return defaults


def save_settings(data: dict) -> None:
    """Persist settings to disk."""
    os.makedirs("data", exist_ok=True)
    with open(SETTINGS_PATH, "w") as f:
        json.dump(data, f, indent=2)
