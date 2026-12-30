import sounddevice as sd
import scipy.io.wavfile as wav
import numpy as np
import speech_recognition as sr
from googletrans import Translator

microphone = 4
info = sd.query_devices(microphone)

duration = 5
sample_rate = 44100

recognizer = sr.Recognizer()
translator = Translator()

print("Поддерживаемые языки:")
print("en английский")
print("es испанский")
print("it итальянский")
print("fr французский")
print("de немецкий")
print("pl польский")
print("tr турецкий")
print("pt португальский")

while True:
    print("ГОВОРИ")

    recording = sd.rec(
        int(duration * sample_rate),
        samplerate=sample_rate,
        channels=1,
        dtype='int16',
        device=microphone
    )
    sd.wait()

    wav.write("output.wav", sample_rate, recording)
    print("Запись завершена, распознаем")

    with sr.AudioFile("output.wav") as source:
        audio = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio, language="ru-RU")
        print("Ты сказал:", text)

        lang = input("Введите код языка: ").strip()
        translated = translator.translate(text, dest=lang)
        print("Перевод:", translated.text)

    except sr.UnknownValueError:
        print("Не удалось распознать речь")
    except sr.RequestError as e:
        print("Ошибка сервиса:", e)

    again = input("Еще раз? да или нет: ").strip().lower()
    if again != "да":
        print("Программа завершена")
        break
