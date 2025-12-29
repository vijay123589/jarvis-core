import speech_recognition as sr

recognizer = sr.Recognizer()

def listen():
    try:
        with sr.Microphone() as source:
            audio = recognizer.listen(source)
        return recognizer.recognize_google(audio).lower()
    except:
        return ""
