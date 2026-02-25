import subprocess
from faster_whisper import WhisperModel
import sys
import argparse
import re
import os
from pathlib import Path
import sounddevice as sd
import numpy as np
import wave
from datetime import datetime
import shutil

# ----------------------------
# CONFIG
# ----------------------------
WHISPER_MODEL_SIZE = "small"   # "tiny", "base", "small", "medium", "large-v2"
OLLAMA_MODEL = "mistral"       # Mistral has a 32K context window
NOTES_FILE = "notes.md"
TRANSCRIPT_FILE = "transcript.txt"
# ----------------------------
OUTPUT_DIR = "output/"
COMPLETED_DIR = "completed-recordings/"


def transcribe_audio(audio_file: str) -> str:
    """Transcribe audio using faster-whisper."""
    print(f"[INFO] Loading Whisper model: {WHISPER_MODEL_SIZE}")
    model = WhisperModel(WHISPER_MODEL_SIZE)

    print(f"[INFO] Transcribing {audio_file}...")
    segments, info = model.transcribe(audio_file)

    transcript = " ".join([segment.text for segment in segments])
    return transcript


def record_and_transcribe_mic(output_wav: str) -> str:
    """Record from microphone, save to WAV, and transcribe in near real-time."""
    samplerate = 16000
    channels = 1
    chunk_duration = 2  # seconds per chunk
    chunk_size = int(samplerate * chunk_duration)
    print("[INFO] Recording from microphone. Press Ctrl+C to stop.")
    frames = []
    model = WhisperModel(WHISPER_MODEL_SIZE)
    transcript_chunks = []
    try:
        with sd.InputStream(samplerate=samplerate, channels=channels, dtype='int16') as stream:
            while True:
                data, _ = stream.read(chunk_size)
                frames.append(data)
                # Save chunk to temp WAV
                temp_wav = "temp_chunk.wav"
                chunk_audio = np.array(data, dtype='int16')
                with wave.open(temp_wav, 'wb') as wf:
                    wf.setnchannels(channels)
                    wf.setsampwidth(2)
                    wf.setframerate(samplerate)
                    wf.writeframes(chunk_audio.tobytes())
                # Transcribe chunk
                segments, info = model.transcribe(temp_wav)
                chunk_text = " ".join([segment.text for segment in segments])
                if chunk_text.strip():
                    print(f"[REAL-TIME] {chunk_text}")
                    transcript_chunks.append(chunk_text)
    except KeyboardInterrupt:
        print("[INFO] Recording stopped.")

    # Save full audio
    audio = np.concatenate(frames, axis=0)
    with wave.open(output_wav, 'wb') as wf:
        wf.setnchannels(channels)
        wf.setsampwidth(2)
        wf.setframerate(samplerate)
        wf.writeframes(audio.tobytes())
    print(f"[INFO] Audio saved to {output_wav}")

    # Combine all transcript chunks
    transcript = " ".join(transcript_chunks)
    return transcript


def summarize_with_ollama(transcript: str, description: str, context_window: int = 32000) -> str:
    """Send transcript to Ollama for summarization, handling long transcripts in chunks."""
    print(f"[INFO] Summarizing with Ollama model: {OLLAMA_MODEL}")

    # Split transcript into chunks that fit the context window
    # context_window is in tokens, but we approximate with characters assuming 1 token ≈ 4 chars
    max_chars = context_window * 4
    chunks = [transcript[i:i+max_chars] for i in range(0, len(transcript), max_chars)]
    chunk_summaries = []

    for idx, chunk in enumerate(chunks):
        print(f"[INFO] Summarizing chunk {idx+1}/{len(chunks)}")
        prompt = (
            "Summarize the following transcript into clear, structured study notes with bullet points. "
            "For each main topic, provide specific details, definitions, and examples. "
            "Compare related ideas, listing their key characteristics and differences. "
            "Highlight important terms and provide concise explanations. "
            "Make each bullet point as specific and informative as possible while keeping it concise. "
            f"Keep the summary focused on this class description: {description}\n\n"
            f"{chunk}"
        )
        result = subprocess.run(
            ["ollama", "run", OLLAMA_MODEL],
            input=prompt.encode("utf-8"),
            capture_output=True
        )
        if result.returncode != 0:
            raise RuntimeError(f"Ollama failed: {result.stderr.decode()}")
        chunk_summary = result.stdout.decode("utf-8")
        chunk_summaries.append(chunk_summary)

    if len(chunk_summaries) == 1:
        return chunk_summaries[0]

    # Final summary from all chunk summaries
    print("[INFO] Generating final summary from chunk summaries...")
    all_summaries = "\n\n".join(chunk_summaries)
    final_prompt = (
        "Combine and further summarize the following study note summaries into a single, clear, structured set of study notes with bullet points. "
        "For each main topic, provide specific details, definitions, and examples. "
        "If models, methods, or concepts are discussed, compare and contrast them directly, listing their key characteristics and differences. "
        "Highlight important terms and provide concise explanations. "
        "Make each bullet point as specific and informative as possible while keeping it concise. "
        f"Keep the summary focused on this class description: {description}\n\n"
        f"{all_summaries}"
    )
    result = subprocess.run(
        ["ollama", "run", OLLAMA_MODEL],
        input=final_prompt.encode("utf-8"),
        capture_output=True
    )
    if result.returncode != 0:
        raise RuntimeError(f"Ollama failed: {result.stderr.decode()}")
    return result.stdout.decode("utf-8")


def generate_class_notes_from_summary(summary: str, description: str) -> str:
    """Generate concise class-style notes (bullets and examples) from the summary text using Ollama."""
    print(f"[INFO] Generating class notes from summary with model: {OLLAMA_MODEL}")
    prompt = (
        "You are an expert teaching assistant. Given the following class summary, produce concise, well-structured class notes. "
        "Output clear bullet points that capture the main ideas, include short examples or mini-explanations for tricky concepts, and keep each bullet focused and actionable. "
        f"Use the class description as context: {description}\n\n"
        f"Summary:\n{summary}"
    )
    result = subprocess.run(
        ["ollama", "run", OLLAMA_MODEL],
        input=prompt.encode("utf-8"),
        capture_output=True
    )
    if result.returncode != 0:
        raise RuntimeError(f"Ollama failed generating notes: {result.stderr.decode()}")
    return result.stdout.decode("utf-8")


def save_output(transcript: str, summary: str, notes: str, output_path: str):
    """Save transcript, summary, and generated class notes to a markdown file."""
    print(f"[INFO] Saving results to {output_path}")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("# Transcript\n\n")
        f.write(transcript.strip() + "\n\n")
        f.write("# Summary\n\n")
        f.write(summary.strip() + "\n\n")
        f.write("# Notes\n\n")
        f.write(notes.strip() + "\n")


def main():
    # Args: [audio_file1] [audio_file2] ... [name]
    output_base = Path(OUTPUT_DIR)
    output_base.mkdir(exist_ok=True)

    parser = argparse.ArgumentParser(description="Transcribe and summarize audio into study notes.")
    parser.add_argument("-d", "--description", help="Short class description to focus the summary.")
    parser.add_argument("audio_files", nargs="*", help="Audio file paths (omit for mic mode).")
    parser.add_argument("-n", "--name", help="Output name for mic mode (default: timestamp).")
    parser.add_argument("--fill-existing", action="store_true", help="Scan the output directory for existing note files and generate/fill missing Notes sections.")
    parser.add_argument("--scan-path", help="Path to scan when using --fill-existing (defaults to output/)")
    args = parser.parse_args()

    description = args.description
    # If we're running in fill-existing mode, don't prompt for a description — use empty string if not provided.
    if args.fill_existing:
        if not description:
            description = ""
    else:
        if not description:
            description = input("Enter a short class description to guide the summary: ").strip()
            if not description:
                description = "General class notes"

    # Option: scan existing output folders and fill missing Notes
    if args.fill_existing:
        scan_dir = Path(args.scan_path) if args.scan_path else Path(OUTPUT_DIR)
        if not scan_dir.exists():
            print(f"Error: scan path not found: {scan_dir}")
            return
        print(f"[INFO] Scanning {scan_dir} for existing note files to fill Notes section...")
        fill_notes_for_existing_outputs(scan_dir)
        return

    if len(args.audio_files) == 0:
        # Mic mode default
        # Optional name arg
        if args.name:
            name = args.name
        else:
            name = datetime.now().strftime('%Y%m%d_%H%M%S')
        output_dir = output_base / name
        output_dir.mkdir(exist_ok=True)
        wav_path = output_dir / f"{name}.wav"
        transcript = record_and_transcribe_mic(str(wav_path))
        summary = summarize_with_ollama(transcript, description)
        notes = generate_class_notes_from_summary(summary, description)
        notes_path = output_dir / NOTES_FILE
        save_output(transcript, summary, notes, str(notes_path))
        print(f"[DONE] Transcript and notes saved to {notes_path}")
        return

    # File mode: support multiple files
    completed_base = Path(COMPLETED_DIR)
    completed_base.mkdir(exist_ok=True)
    
    for audio_file in args.audio_files:
        if not Path(audio_file).exists():
            print(f"Error: file not found: {audio_file}")
            continue
        audio_stem = Path(audio_file).stem
        output_dir = output_base / audio_stem
        output_dir.mkdir(exist_ok=True)

        transcript = transcribe_audio(audio_file)
        summary = summarize_with_ollama(transcript, description)
        notes = generate_class_notes_from_summary(summary, description)

        notes_path = output_dir / NOTES_FILE
        save_output(transcript, summary, notes, str(notes_path))

        print(f"[DONE] Transcript and notes saved to {notes_path}")
        
        # Move completed audio file to completed-recordings directory
        audio_path = Path(audio_file)
        dest_path = completed_base / audio_path.name
        shutil.move(str(audio_path), str(dest_path))
        print(f"[INFO] Moved {audio_path.name} to {COMPLETED_DIR}")


def extract_sections_from_notes_file(path: str) -> dict:
    """Extract Transcript, Summary, and Notes sections (if present) from a notes markdown file."""
    text = Path(path).read_text(encoding="utf-8")
    sections = {"transcript": "", "summary": "", "notes": ""}

    # Helper to find header positions
    def find_header(header_variants):
        positions = []
        for h in header_variants:
            m = re.search(rf"(?m)^#\s*{re.escape(h)}\s*$", text)
            if m:
                positions.append((m.start(), h))
        return min(positions)[0] if positions else None

    # Find start indices
    transcript_idx = find_header(["Transcript"])
    summary_idx = find_header(["Summary", "Summary / Notes"])
    notes_idx = find_header(["Notes"])

    # If transcript exists
    if transcript_idx is not None:
        start = re.search(r"(?m)^#\s*Transcript\s*$", text).end()
        end_candidates = [i for i in [summary_idx, notes_idx] if i is not None and i > start]
        end = min(end_candidates) if end_candidates else len(text)
        sections["transcript"] = text[start:end].strip()

    if summary_idx is not None:
        m = re.search(r"(?m)^#\s*(?:Summary|Summary / Notes)\s*$", text)
        start = m.end()
        end_candidates = [i for i in [notes_idx] if i is not None and i > start]
        end = min(end_candidates) if end_candidates else len(text)
        sections["summary"] = text[start:end].strip()

    if notes_idx is not None:
        m = re.search(r"(?m)^#\s*Notes\s*$", text)
        start = m.end()
        end = len(text)
        sections["notes"] = text[start:end].strip()

    return sections


def fill_notes_for_existing_outputs(scan_path: Path):
    """Scan subdirectories in scan_path and generate Notes if missing or empty."""
    for child in scan_path.iterdir():
        if child.is_dir():
            notes_file = child / NOTES_FILE
            if not notes_file.exists():
                continue
            print(f"[INFO] Processing existing file: {notes_file}")
            sections = extract_sections_from_notes_file(str(notes_file))
            summary_text = sections.get("summary", "").strip()
            existing_notes = sections.get("notes", "").strip()
            transcript_text = sections.get("transcript", "").strip()

            if not summary_text:
                print(f"[WARN] No Summary found in {notes_file}; skipping.")
                continue

            if existing_notes:
                print(f"[SKIP] Notes already present in {notes_file}; skipping.")
                continue

            # Generate notes and overwrite file (preserving transcript and summary)
            try:
                generated_notes = generate_class_notes_from_summary(summary_text, "")
            except Exception as e:
                print(f"[ERROR] Failed to generate notes for {notes_file}: {e}")
                continue

            save_output(transcript_text, summary_text, generated_notes, str(notes_file))
            print(f"[DONE] Filled Notes for {notes_file}")


if __name__ == "__main__":
    main()
