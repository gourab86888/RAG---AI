import whisper # type: ignore

model = whisper.load_model("large-v2")

result = model.transcribe("audios/sample.mp3",
                          language="hi",
                          task="translate",
                          word_timestamps=False)


chunks = []
for segment in result["segments"]:
    chunks.append({
        "start": segment["start"],
        "end": segment["end"],
        "text": segment["text"]
    })

print(chunks)