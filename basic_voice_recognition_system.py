import speech_recognition as sr
import pyttsx3
import pywhatkit
import datetime
import wikipedia
import traceback

phone_number = {"ravi": "12345", "ganesh": "56789", "jimin": "13579", "raja": "24680"}
acc_number = {"ravi": "12345", "ganesh": "56789", "jimin": "13579", "raja": "24680"}


r = sr.Recognizer()

def speak(command):
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.say(command)
    engine.runAndWait()

def commands():
    try:
        with sr.Microphone() as source:
            r.adjust_for_ambient_noise(source)
            print("listening....ans now..")
            audioin = r.listen(source, timeout=5, phrase_time_limit=8)
            print("audio captured")
            my_text = r.recognize_google(audioin)
            my_text = my_text.lower()
            print(my_text)
            if 'play' in my_text:
                my_text = my_text.replace('play', '')
                speak('playing ' + my_text)
                pywhatkit.playonyt(my_text)
            elif 'date' in my_text:
                today = datetime.date.today()
                speak(str(today))
            elif 'time' in my_text:
                timenow = datetime.datetime.now().strftime('%H:%M')
                speak(timenow)
            elif "who is" in my_text:
                person = my_text.replace('who is', '')
                info = wikipedia.summary(person, 1)
                speak(info)
            elif "phone number" in my_text:
                names = list(phone_number)
                for name in names:
                    if name in my_text:
                        speak(name + "phone number is" + phone_number[name])
                        print(name + "phone number is" + phone_number[name])
            elif "account number" in my_text:
                banks = list(acc_number)
                for bank in banks:
                    if bank in my_text:
                        speak(bank + "account number is" + acc_number[bank])
                        print(bank + "account number is" + acc_number[bank])
            else:
                speak("Please enter a valid command")


    except Exception as e:

        traceback.print_exc()
while True:
    commands()
