# Note Taker

This project transcribes audio files and summarizes them into structured study notes using Whisper and Ollama.

## Usage

### Transcribe one or more audio files

1. Place your audio files (e.g., `.m4a`, `.mp3`) in the project directory.
2. Run:
   ```powershell
   python main.py <audiofile1> <audiofile2> ...
   ```
   Example:
   ```powershell
   python main.py "HRM 9-4 First Day.m4a" "Lecture2.mp3"
   ```
3. Each transcript and summary will be saved in its own subdirectory under the `output` folder, named after the audio file.

### How summarization works

- If the transcript is longer than the LLM's context window (e.g., Mistral's 32K tokens), it is split into chunks.
- Each chunk is summarized separately.
- All chunk summaries are then combined and sent to the LLM one more time to generate a final, concise summary.

### Microphone mode (default if no file is provided)

1. Run:

   ```powershell
   python main.py
   ```

   This will record from your microphone until you press Ctrl+C. The recording will be saved in a folder named with the current datetime stamp.

2. Optionally, provide a name for the recording:
   ```powershell
   python main.py <recording_name>
   ```
   This will save the recording and output files in a folder named `<recording_name>`.

### Dependencies

- Python 3.8+
- `faster-whisper`, `sounddevice`, `numpy` (see `requirements.txt`)
- Ollama must be installed separately (see below)

## Requirements

- Python 3.8+
- See `requirements.txt` for Python dependencies.
- Ollama must be installed separately (not via pip). Download and install from [Ollama's website](https://ollama.com/download).

## Setting up Ollama

1. Download and install Ollama from [https://ollama.com/download](https://ollama.com/download).
2. Start the Ollama server (it usually runs automatically after installation).
3. Pull the required model (e.g., mistral) using the command:
   ```powershell
   ollama pull mistral
   ```
4. Ensure Ollama is running before using this project.

## Features

- Transcribes audio using faster-whisper
- Summarizes transcript using Ollama (local LLM)
- Saves output in Markdown format
