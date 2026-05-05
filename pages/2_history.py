import streamlit as st
import json
import os

st.set_page_config(page_title="Transcript History", page_icon="📋", layout="centered")

st.sidebar.title("🎙️ Audio to Text")
st.sidebar.markdown("---")
st.sidebar.page_link("app.py",               label="🏠 Home")
st.sidebar.page_link("pages/1_transcribe.py", label="🎧 Transcribe Audio")
st.sidebar.page_link("pages/2_history.py",    label="📋 Transcript History")
st.sidebar.page_link("pages/3_settings.py",   label="⚙️ Settings")

st.title("📋 Transcript History")

HISTORY_PATH = "data/history.json"

if not os.path.exists(HISTORY_PATH):
    st.info("No transcripts yet. Go to **Transcribe Audio** to create your first one!")
    st.stop()

try:
    with open(HISTORY_PATH, "r", encoding="utf-8") as f:
        raw = f.read().strip()
        history = json.loads(raw) if raw else []
except (json.JSONDecodeError, ValueError):
    import shutil
    shutil.copy(HISTORY_PATH, HISTORY_PATH + ".bak")
    history = []
    st.warning("⚠️ History file was corrupted and has been reset. A backup was saved as history.json.bak")

if not history:
    st.info("No transcripts yet.")
    st.stop()

st.markdown(f"**{len(history)} transcript(s)** saved.")

# ── Clear all button ──────────────────────────────────────────────────────────
if st.button("🗑️ Clear All History", type="secondary"):
    os.remove(HISTORY_PATH)
    st.success("History cleared!")
    st.rerun()

st.markdown("---")

# ── List transcripts ──────────────────────────────────────────────────────────
for i, entry in enumerate(reversed(history)):
    idx = len(history) - i
    with st.expander(f"📄 {entry['filename']}  |  {entry['date']}  |  {entry['words']:,} words"):
        c1, c2, c3, c4 = st.columns(4)
        c1.metric("Duration", entry.get("duration", "—"))
        c2.metric("Model",    entry.get("model", "—"))
        c3.metric("Language", entry.get("language", "—"))
        c4.metric("Words",    f"{entry.get('words', 0):,}")

        st.text_area("Transcript", entry["transcript"], height=250, key=f"ta_{i}")

        base = os.path.splitext(entry["filename"])[0]
        d1, d2 = st.columns(2)
        d1.download_button(
            "⬇️ Download .txt", entry["transcript"],
            f"{base}_transcript.txt", "text/plain",
            use_container_width=True, key=f"dl_txt_{i}"
        )
        d2.download_button(
            "⬇️ Download .md",
            f"# Transcript: {entry['filename']}\n\n{entry['transcript']}",
            f"{base}_transcript.md", "text/markdown",
            use_container_width=True, key=f"dl_md_{i}"
        )
