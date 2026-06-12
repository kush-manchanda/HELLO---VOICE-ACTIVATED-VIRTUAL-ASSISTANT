
# HELLO - VOICE-ACTIVATED VIRTUAL ASSISTANT 
import speech_recognition as sr
import webbrowser
import pyttsx3
import time
import musiclibrary

recognizer= sr.Recognizer()
engine=pyttsx3.init()
ttsx=pyttsx3.init()


def speak(text):

    engine.say(text)
    engine.runAndWait()

def processcommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
         song=c.lower().split(" ")[1]
         link=musiclibrary.music[song] 
         webbrowser.open(link) 

if __name__== "__main__":
    speak("Initialising hello....")
    while True:
        #Listen For the wake word Delta
        #Obtain audio from the microphone
        r=sr.Recognizer()


        #Recognize Speech Using Google
        print("Recognising")
        try:
            with sr.Microphone() as source:
                print("Listening..")
                
                audio=r.listen(source,timeout=3,phrase_time_limit=3)
            word=r.recognize_google(audio)
            if(word.lower() == "hello"):
                speak("ya")
                time.sleep(1)
                #Listen For Command
                with sr.Microphone() as source:
                    print("Hello is Activated..")
                    audio=r.listen(source)
                    command=r.recognize_google(audio)
                    processcommand(command)

            print()
        except Exception as e:
            print("Couldn't Understand")



