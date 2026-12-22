import speech_recognition
import speech_recognition as sr
import pyaudio


recognition = sr.Recognizer() # создание распознавателя
mic = speech_recognition.Microphone() # создание объекта микрофона


with mic as source: # открытие микрофона для работы
    recognition.adjust_for_ambient_noise(source)  # калибровка распознавателя с учётом фонового шума

    while True:
        try:
            print("Говорите, пожалуйста")
            audio = recognition.listen(source)  # запись речи пользователя
            text = recognition.recognize_google(audio, language='ru-RU')  # преобразование аудио в текст
            print(text)
        except sr.UnknownValueError:
            print("Речь не распознана")
        except sr.RequestError:
            print("Ошибка соединения с сервисом распознавания")


# recognition.dynamic_energy_threshold = True # автоматическая настройка порога чувствительности
# recognition.pause_threshold = 0.8 # длительность паузы (в секундах), после которой запись завершается
# recognition.operation_timeout = None # отсутствие ограничения времени ожидания ответа сервиса