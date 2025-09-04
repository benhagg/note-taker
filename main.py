import subprocess
from faster_whisper import WhisperModel
import sys
from pathlib import Path

# ----------------------------
# CONFIG
# ----------------------------
WHISPER_MODEL_SIZE = "small"   # "tiny", "base", "small", "medium", "large-v2"
OLLAMA_MODEL = "mistral"       # Change to the LLM you’ve pulled with Ollama
NOTES_FILE = "notes.md"
TRANSCRIPT_FILE = "transcript.txt"
# ----------------------------
OUTPUT_DIR = "output/"


def transcribe_audio(audio_file: str) -> str:
    """Transcribe audio using faster-whisper."""
    print(f"[INFO] Loading Whisper model: {WHISPER_MODEL_SIZE}")
    model = WhisperModel(WHISPER_MODEL_SIZE)

    print(f"[INFO] Transcribing {audio_file}...")
    segments, info = model.transcribe(audio_file)

    transcript = " ".join([segment.text for segment in segments])
    return transcript


def summarize_with_ollama(transcript: str) -> str:
    """Send transcript to Ollama for summarization."""
    print(f"[INFO] Summarizing with Ollama model: {OLLAMA_MODEL}")

    # Prepare prompt
    prompt = f"Summarize the following lecture transcript into clear, structured study notes with bullet points:\n\n{transcript}"

    # Run ollama via CLI
    result = subprocess.run(
        ["ollama", "run", OLLAMA_MODEL],
        input=prompt.encode("utf-8"),
        capture_output=True
    )

    if result.returncode != 0:
        raise RuntimeError(f"Ollama failed: {result.stderr.decode()}")

    return result.stdout.decode("utf-8")


def save_output(transcript: str, summary: str, output_path: str):
    """Save transcript and summary to a markdown file."""
    print(f"[INFO] Saving results to {output_path}")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("# Transcript\n\n")
        f.write(transcript.strip() + "\n\n")
        f.write("# Summary / Notes\n\n")
        f.write(summary.strip() + "\n")


def main():
    if len(sys.argv) < 2:
        print("Usage: python app.py <audiofile>")
        sys.exit(1)

    audio_file = sys.argv[1]
    if not Path(audio_file).exists():
        print(f"Error: file not found: {audio_file}")
        sys.exit(1)

    # Create output directory named after audio file (without extension)
    audio_stem = Path(audio_file).stem
    output_dir = Path(audio_stem)
    output_dir.mkdir(exist_ok=True)

    transcript = transcribe_audio(audio_file)
    summary = summarize_with_ollama(transcript)

    notes_path = output_dir / NOTES_FILE
    save_output(transcript, summary, str(notes_path))

    print(f"[DONE] Transcript and notes saved to {notes_path}")


if __name__ == "__main__":
    main()
