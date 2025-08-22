import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import openai

# Initialize recognizer and TTS engine
recognizer = sr.Recognizer()
engine = pyttsx3.init()

def speak(text):
    engine.say(text)
    engine.runAndWait()

def aiProcess(command):
    client = openai.OpenAI(api_key="<Your Key Here>")

    completion = client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {"role": "system", "content": "You are a virtual assistant named Jarvis skilled in general tasks like Alexa and Google Cloud. Give short responses please."},
            {"role": "user", "content": command}
        ]
    )
    return completion.choices[0].message.content


def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        if song in musiclibrary.music:
            link = musiclibrary.music[song]
            webbrowser.open(link)
        else:
            speak("Song not found in library")
    else:
        output = aiProcess(c)
        speak(output)


if __name__ == "__main__":
    speak("Initializing Jarvis...")

    # List microphones so user knows correct index
    print("Available microphones:")
    for index, name in enumerate(sr.Microphone.list_microphone_names()):
        print(index, name)

    # Change device_index if needed (default = system default mic)
    mic_index = None   # set to e.g. 1 if you want a specific mic

    while True:
        try:
            with sr.Microphone(device_index=mic_index) as source:
                recognizer.adjust_for_ambient_noise(source, duration=2)  # calibrate to noise
                print("Listening for wake word...")
                audio = recognizer.listen(source, timeout=10, phrase_time_limit=5)

            word = recognizer.recognize_google(audio, language="en-IN")
            print("Heard:", word)

            if "jarvis" in word.lower():   # flexible wake word check
                speak("Yes?")
                with sr.Microphone(device_index=mic_index) as source:
                    recognizer.adjust_for_ambient_noise(source, duration=2)
                    print("Jarvis Active... Listening for command")
                    audio = recognizer.listen(source, timeout=10, phrase_time_limit=7)

                command = recognizer.recognize_google(audio, language="en-IN")
                print("Command:", command)
                processCommand(command)

        except sr.UnknownValueError:
            print("Speech Recognition could not understand audio")
        except sr.RequestError as e:
            print("Could not request results from Google; {0}".format(e))
        except Exception as e:
            print("Error:", e)
