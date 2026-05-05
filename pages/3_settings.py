import streamlit as st
import json
import os
from utils.helpers import get_settings, save_settings

st.set_page_config(page_title="Settings", page_icon="⚙️", layout="centered")

st.sidebar.title("🎙️ Audio to Text")
st.sidebar.markdown("---")
st.sidebar.page_link("app.py",               label="🏠 Home")
st.sidebar.page_link("pages/1_transcribe.py", label="🎧 Transcribe Audio")
st.sidebar.page_link("pages/2_history.py",    label="📋 Transcript History")
st.sidebar.page_link("pages/3_settings.py",   label="⚙️ Settings")

st.title("⚙️ Settings")
st.markdown("Set your default preferences for transcription.")

saved = get_settings()

with st.form("settings_form"):
    st.subheader("🤖 Model Settings")
    model_size = st.selectbox(
        "Default Whisper Model",
        ["tiny", "base", "small", "medium", "large-v2"],
        index=["tiny", "base", "small", "medium", "large-v2"].index(saved.get("model_size", "base")),
        help="base = best speed/accuracy balance on CPU",
    )
    compute_type = st.selectbox(
        "Default Compute Type",
        ["int8", "float32"],
        index=["int8", "float32"].index(saved.get("compute_type", "int8")),
        help="int8 is 2–3x faster with minimal accuracy loss",
    )

    st.subheader("🌍 Language Settings")
    ALL_LANG_NAMES = [
        "Auto Detect","Afrikaans","Albanian","Amharic","Arabic","Armenian",
        "Azerbaijani","Bengali","Bulgarian","Burmese","Catalan","Chinese",
        "Croatian","Czech","Danish","Dutch","English","Estonian","Finnish",
        "French","Georgian","German","Greek","Gujarati","Hebrew","Hindi",
        "Hungarian","Icelandic","Indonesian","Italian","Japanese","Kannada",
        "Kazakh","Khmer","Korean","Latvian","Lithuanian","Macedonian","Malay",
        "Malayalam","Maltese","Marathi","Mongolian","Nepali","Norwegian",
        "Persian","Polish","Portuguese","Punjabi","Romanian","Russian",
        "Serbian","Sinhala","Slovak","Slovenian","Somali","Spanish","Swahili",
        "Swedish","Tagalog","Tamil","Telugu","Thai","Turkish","Ukrainian",
        "Urdu","Uzbek","Vietnamese","Welsh","Yoruba",
    ]
    selected_languages = st.multiselect(
        "Default Language(s)",
        options=ALL_LANG_NAMES,
        default=saved.get("selected_languages", ["Auto Detect"]),
        help="Select one or more languages. Use 'Auto Detect' for automatic detection.",
    )
    if not selected_languages:
        selected_languages = ["Auto Detect"]

    st.subheader("✂️ Chunking Settings")
    chunk_minutes = st.slider(
        "Default Chunk Size (minutes)",
        5, 30, saved.get("chunk_minutes", 15),
        help="Larger chunks = fewer API calls but more RAM usage",
    )

    st.subheader("📁 Upload Settings")
    max_upload_mb = st.number_input(
        "Max Upload Size (MB)",
        min_value=100, max_value=5000,
        value=saved.get("max_upload_mb", 2000),
        step=100,
        help="Requires editing .streamlit/config.toml to take effect",
    )

    submitted = st.form_submit_button("💾 Save Settings", use_container_width=True, type="primary")

if submitted:
    save_settings({
        "model_size":         model_size,
        "compute_type":       compute_type,
        "selected_languages": selected_languages,
        "chunk_minutes":      chunk_minutes,
        "max_upload_mb":      max_upload_mb,
    })
    st.success("✅ Settings saved!")

st.markdown("---")
st.subheader("📌 Tips")
st.markdown("""
- **tiny / base + int8** → fastest, good for clear speech
- **small / medium** → better for accents or noisy audio
- **large-v2** → most accurate, but slow on CPU (needs ~10 GB RAM)
- **Chunk size 15 min** → good balance of speed and memory usage
""")
