# Gemini TTS Python Sample

A minimal Python example that generates speech audio using the Gemini Text-to-Speech API and saves it as a WAV file.

## Prerequisites

- Python
- uv

## Installation

Clone the repository and install dependencies:
```bash
git clone https://github.com/R-Tatara/gemini-tts.git
cd gemini-tts
uv sync
```

## Configuration

Modify the `GOOGLE_API_KEY` variable in the script:
```Python
GOOGLE_API_KEY = "your-api-key"
```

## Usage

Run the script:
```bash
uv run python main.py
```

## License

MIT