from gtts import gTTS

text = "hello DD"

tts = gTTS(text=text,lang="en")

tts.save("audio.mp3")

print("done")
