import subprocess
from faster_whisper import WhisperModel
import sys
import argparse
from pathlib import Path
import sounddevice as sd
import numpy as np
import wave
from datetime import datetime

# ----------------------------
# CONFIG
# ----------------------------
WHISPER_MODEL_SIZE = "small"   # "tiny", "base", "small", "medium", "large-v2"
OLLAMA_MODEL = "mistral"       # Mistral has a 32K context window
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


def save_output(transcript: str, summary: str, output_path: str):
    """Save transcript and summary to a markdown file."""
    print(f"[INFO] Saving results to {output_path}")
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("# Transcript\n\n")
        f.write(transcript.strip() + "\n\n")
        f.write("# Summary / Notes\n\n")
        f.write(summary.strip() + "\n")


def main():
    # Args: [audio_file1] [audio_file2] ... [name]
    output_base = Path(OUTPUT_DIR)
    output_base.mkdir(exist_ok=True)

    parser = argparse.ArgumentParser(description="Transcribe and summarize audio into study notes.")
    parser.add_argument("-d", "--description", help="Short class description to focus the summary.")
    parser.add_argument("audio_files", nargs="*", help="Audio file paths (omit for mic mode).")
    parser.add_argument("-n", "--name", help="Output name for mic mode (default: timestamp).")
    args = parser.parse_args()

    description = args.description
    if not description:
        description = input("Enter a short class description to guide the summary: ").strip()
        if not description:
            description = "General class notes"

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
        notes_path = output_dir / NOTES_FILE
        save_output(transcript, summary, str(notes_path))
        print(f"[DONE] Transcript and notes saved to {notes_path}")
        return

    # File mode: support multiple files
    for audio_file in args.audio_files:
        if not Path(audio_file).exists():
            print(f"Error: file not found: {audio_file}")
            continue
        audio_stem = Path(audio_file).stem
        output_dir = output_base / audio_stem
        output_dir.mkdir(exist_ok=True)

        transcript = transcribe_audio(audio_file)
        summary = summarize_with_ollama(transcript, description)

        notes_path = output_dir / NOTES_FILE
        save_output(transcript, summary, str(notes_path))

        print(f"[DONE] Transcript and notes saved to {notes_path}")


if __name__ == "__main__":
    main()
