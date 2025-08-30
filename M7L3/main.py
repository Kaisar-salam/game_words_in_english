import sounddevice as sd
import numpy as np
import scipy.io.wavfile as wav
import speech_recognition as sr
from googletrans import Translator 
import random

welcome = r"""
╔══════════════════════════════╗
║   🎤  ИГРА: УГАДАЙ СЛОВО 🎮   ║
╚══════════════════════════════╝
"""
print(welcome)

words_by_level = {
    "easy": ["кот", "собака", "яблоко", "молоко", "солнце"],
    "medium": ["банан", "школа", "друг", "окно", "жёлтый"],
    "hard": ["технология", "университет", "информация", "произношение", "воображение"]
}

level = input("🎯Выберите уровень сложности из [easy, medium, hard]:\n").lower()
score = 0
total = 1
while True:
    word = random.choice(words_by_level[level])
    print(f"✨скажите слово {word} на английском")

    translator = Translator()
    translated = translator.translate(word, dest='en')  # здесь 'en' — это английский

    i=1
    while i<4:
        duration = 5  # секунды записи
        sample_rate = 44100

        print("Говори...")
        recording = sd.rec(
        int(duration * sample_rate), # длительность записи в сэмплах
        samplerate=sample_rate,      # частота дискретизации
        channels=1,                  # 1 — это моно
        dtype="int16")               # формат аудиоданных
        sd.wait()  # ждём завершения записи

        wav.write("output.wav", sample_rate, recording)
        print("🔎Запись завершена, теперь распознаём...\n")

        recognizer = sr.Recognizer()
        with sr.AudioFile("output.wav") as source:
            audio = recognizer.record(source)
            try:
                text = recognizer.recognize_google(audio, language="en-US")
            except sr.UnknownValueError:             # - если Google не понял речь (шум, молчание)
                print("❌ Не удалось распознать речь.")
            except sr.RequestError as e:             # - если нет интернета или API недоступен
                print(f"⚠️ Ошибка сервиса: {e}")
        translated_word = translated.text.lower().strip()

        if translated_word != text.lower().strip() :
            print("❌ Слово было сказано не правильно")
            print(f"вот как вы его сказали {text}")
            print("🔄 попробуйте еще раз\n")
            i=i+1
            if i == 3:
                hint = translated_word[:2]  
                print(f"💡 Подсказка: слово начинается с '{hint}...\n'")
        else:
            print(f"✅ вы молодцы, сказали с {i}  попытки  🎉")
            print(f"Слово было {translated_word} \n")
            score += (4 - i)
            break
        print(f"📊 Ваш результат: {score} баллов из {total*3} возможных\n")
    else:
        print(f"Правильный ответ был: {translated_word}\n")
    total += 1
    again= input("👉Хотите прдолжить ? (yes/no)\n").lower().strip()
    if again == "no" :
        print("🏁Спасибо за игру! С вами было весело поработать")
        print(f"🎯 Итоговый результат: {score} очков из {total*3}")
        print("Спасибо за игру! 🌟 До встречи 👋")
        break

