from datetime import datetime
import os

print("Generating transcription report...")

# Read transcription file
with open("output/transcript.txt", "r", encoding="utf-8") as file:
    transcript = file.read().strip()

# Calculate statistics
word_count = len(transcript.split())
character_count = len(transcript)

# Get audio file size
audio_size = os.path.getsize("output/audio.flac")

# Get current date and time
current_date = datetime.now().strftime("%d-%m-%Y %H:%M:%S")

# Generate report
report = f"""
# AI Transcription Report

## Project Information

- Project: AI Transcription Pipeline
- Generated On: {current_date}
- AI Model: Whisper Base
- Audio Format: FLAC
- Audio Size: {audio_size} bytes

## Transcription Statistics

- Total Words: {word_count}
- Total Characters: {character_count}

## Transcribed Text

{transcript}

## Status

Transcription completed successfully.
"""

# Save report
with open("output/report.md", "w", encoding="utf-8") as file:
    file.write(report)

print("Report generated successfully!")
print("Report saved at: output/report.md")