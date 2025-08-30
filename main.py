import speech_recognition as sr
import webbrowser
import pyttsx3
import musicLibary
import threading
from openai import OpenAI

recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()
    
def aiProcess(command):
    client = OpenAI(api_key="API_KEY")
    
    response = client.chat.completions.create(
    model="gpt-3.5-turbo",   
    messages=[
        {"role": "system", "content": "You are Jarvis, a helpful assistant."},
        {"role": "user", "content": "Hello Jarvis, how are you?"}
    ]
)
    
    return response.choices[0].message.content
    
def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://www.google.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://www.facebook.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLibary.music.get(song, None)
        if link:
            webbrowser.open(link)
        else:
            speak("Sorry, I don't know that song.")
            
    else:
        output = aiProcess(c)
        speak(output)


if __name__ == "__main__":
    speak("Initializing Jarvis...")
    
    while True:
        r = sr.Recognizer()
        try:
            with sr.Microphone() as source:
                print("Listening for wake word...")
                audio = r.listen(source, timeout=5, phrase_time_limit=3)
            command = r.recognize_google(audio)

            if "jarvis" in command.lower():
                threading.Thread(target=speak, args=("Yes",)).start()
                
                # Abhi command suno
                with sr.Microphone() as source:
                    print("Jarvis Active... Listening for command...")
                    audio = r.listen(source)
                    command = r.recognize_google(audio)
                    
                    processCommand(command)
                    
        except Exception as e:
            print("Error:", e)
