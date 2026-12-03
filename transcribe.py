import whisper

print("Loading whisper model...")

model=whisper.load_model("base")

print("Transcribing audio..")

result = model.transcribe("output/audio.flac",fp16=False)
with open("output/transcript.txt","w",encoding="utf-8") as file:
    file.write(result["text"])

print("transcription completed succesfully")
print(result["text"])    