# Note Taker

This project transcribes audio files and summarizes them into structured study notes using Whisper and Ollama.

## Usage

1. Place your audio file (e.g., `.m4a`, `.mp3`) in the project directory.
2. Run the script:
   
   ```powershell
   python main.py <audiofile>
   ```
   Example:
   ```powershell
   python main.py "HRM 9-4 First Day.m4a"
   ```
3. The transcript and notes will be saved in a folder named after your audio file.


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
