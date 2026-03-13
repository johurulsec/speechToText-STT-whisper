
# Speech-to-Text using Whisper

This is a simple Speech-to-Text (STT) sample project using the Whisper model.

## Features
- Convert speech audio to text
- Works with multiple languages including Bangla
- Simple Python implementation

## Project Structure

speech_to_text_whisper/
│
├── main.py
├── transcribe.py
├── requirements.txt
├── audio/
│   └── sample.wav
└── README.md

## Setup

Create virtual environment:

python -m venv env

Activate:

Windows:
env\Scripts\activate

Linux/Mac:
source env/bin/activate

Install dependencies:

pip install -r requirements.txt

Install ffmpeg on your system.

## Run

python main.py

Place your audio file inside the audio folder.
