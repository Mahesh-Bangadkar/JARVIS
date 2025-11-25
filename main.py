import pyttsx3 # txt to speech : ye  humne jarvis ki voice ke liye use kiya hai
import speech_recognition as sr # speech to text : ye humne jarvis ko bolne ke liye use kiya hai
import datetime #this is used for date and time functions
import wikipedia # this is used to fetch data from wikipedia to give the data
#also add the gemini api into it
import webbrowser #for the web browsing functions
import os #this is used to interact with the operating system
import pywhatkit # for playing youtube videos and other web based tasks
import requests 


# Data
API_KEY = "16b638f89c7b72d66542eac59291d998"  # Replace with your OpenWeatherMap API key
CITY_NAME = "Nagpur"  # Replace with your desired city name


def speak(audio):
#this is the voice of jarvis 
    engine = pyttsx3.init('sapi5') # this creates a pyttsx3 engine instance using the SAPI5 speech API
    try:
        voices = engine.getProperty('voices')
        engine.setProperty('voice',voices[3].id) # setting voice to the first voice found
        engine.setProperty('rate', 180) # setting speech rate
    except Exception as e:
        pass
    print(f"JARVIS: {audio}")

    engine.say(audio)
    engine.runAndWait()





def listen_command():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening....")
        r.pause_threshold = 1
        try:
            audio = r.listen(source)
        except sr.WaitTimeoutError:
            print("Sorry sir, no speech detected")
            return "none"
    try:
        print("Recognizing....")
        query = r.recognize_google(audio, language='en-in')
        print(f"User said: {query}\n")
        return query.lower()
    
    except sr.UnknownValueError:
        print("Sorry ,i did not understand that .Could you please repeat?")
        return "None"
    
    except sr.RequestError:
        print("Could not request results from service.")
        return "None"


##..weather function 
def get_weather():
    api_key = API_KEY
    city = CITY_NAME
    base_url = "http://api.openweathermap.org/data/2.5/weather?"
    complete_url = f"{base_url}appid={api_key}&q={city}&units=metric"
    
    try:
        resonse = requests.get(complete_url)
        data = resonse.json()

        if data ["cod"] != "404":
            main = data["main"]
            temperature = main["temp"]
            humidity = main["humidity"]
            weather_desc = data["weather"][0]["description"]

            weather_report = (f"The temperature in {city} is {temperature:.1f}°C with {weather_desc}. "
                              f"The humidity level is {humidity}%."
                              f"The sky is currently {weather_description}")
            return report
        else:
            return f"Weather data not found for {city}. Please check the city name."
            
    except requests.exceptions.RequestException:
        return "Sorry, I can't connect to the weather service. Check your internet connection."
    except Exception:
        return "I encountered an error while processing weather data."
    




# --- NOTES FUNCTIONS ---

# Ab yeh functions 'execute_jarvis' se pehle aayenge
def create_note(text_content):
    """Saves the user's text content to a text file."""
    # File ko 'a' (append) mode mein kholte hain, jisse naya content add ho sake.
    try:
        file = open("jarvis_notes.txt", 'a')
        # Har note ko ek new line aur timestamp ke saath save karte hain.
        timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
        file.write(f"[{timestamp}] - {text_content}\n")
        file.close()
        return True
    except Exception as e:
        print(f"File Save Error: {e}")
        return False

def show_notes():
    """Reads and returns the content of all saved notes."""
    # File ko 'r' (read) mode mein kholte hain.
    try:
        file = open("jarvis_notes.txt", 'r')
        content = file.read()
        file.close()
        return content
    except FileNotFoundError:
        # Agar file exist nahi karti hai.
        return "No notes found, none"
    except Exception as e:
        print(f"File Read Error: {e}")
        return "An error occurred while reading notes."




#the following function will not make jarvis let shut down untill and unless we pauesed it

def execute_jarvis():
    speak("Initiaization complete. Jarvis is now online. Hellow sir ,How may i assist you today?   ")
    while True:
        ##this is the infinite loop which will keep jarvis running

        command = listen_command()

        #1. for the time and date function

        if "time" in command:
            now = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"The Current time is {now}")
        
        elif "date" in command:
            today = datetime.datetime.now().strftime("%B %d")
            speak(f"Today's is {today}")
        
        #2. for the basic conversation
        elif "how are you" in command:
            speak("I am functioning within normal parameters ,sir How can I help you today?")
        #3. if the command is to exit or quit
        elif "exit" in command or "quit" in command or "stop" in command or "bye" in command or "shutdown" in command or "shut down" in command:
            speak("understood sir ,shutting down system. Have a great day!")
            break

        #4. wikipedia search
        elif 'wikipedia' in command: 
            speak('Searching Wikipedia...')
            command = command.replace("wikipedia", "")

            try: 
                results = wikipedia.summary(command,sentences = 3)
                speak("According to Wikipedia...")
                print(results)
                speak(results)
            except wikipedia.exceptions.PageError:
                speak("Sorry sir, I could not find any results for your query on Wikipedia.")
            except Exception as e:
                speak("An error occurred while fetching data from Wikipedia.")
                print(f"Wikipedia Error: {e}")



        #5. open apps
        elif 'open' in command:
            speak("understood sir ,")
            if 'notepad' in command:
                speak("opening notepad")    
                os.startfile('notepad.exe')

            elif 'calculator' in command:
                speak("opening calculator")
                os.startfile('calc.exe')

            elif 'browser' in command or 'google' in command:
                speak("opening google chrome")
                webbrowser.open("chrome.exe")
            elif 'command prompt' in command or 'cmd' in command:
                speak("opening command prompt")
                os.startfile('cmd.exe')
            elif 'word' in command:
                speak("opening microsoft word")
                os.startfile('C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Microsoft Office 2013')
            elif 'excel' in command:
                speak("opening microsoft excel")
                os.startfile('excel.exe')
            elif 'powerpoint' in command:
                speak("opening microsoft powerpoint")
                os.startfile('powerpnt.exe')
            elif 'whatsapp' in command:
                speak("opening whatsapp")
                os.startfile('C:\\Users\\User\\AppData\\Local\\WhatsApp\\WhatsApp.exe') 
            elif 'code' in command or 'visual studio code' in command:
                speak("opening visual studio code")
                os.startfile('Code.exe')
            elif 'youtube' in command:
                speak("opening youtube")
                webbrowser.open("https://www.youtube.com")
            elif 'gmail' in command:
                speak("opening gmail")
                webbrowser.open("https://mail.google.com")
            

            else:
                speak("I am sorry sir , I cannot open that application right now.")





        #6. search on google
        elif 'search for' in command:
            search_query = command.replace("search for", "").strip()

            url = f"https://www.google.com/search?q={search_query}"
            speak(f"Searching for {search_query} on Google.")
            webbrowser.open(url)


        #7. play youtube videos
        elif 'play' in command and ('song' in command or 'music' in command or 'youtube' in command):
            search_term = command.replace("play","").strip()
            speak(f"Playing {search_term} on YouTube.")

            try:
                pywhatkit.playonyt(search_term)
            except Exception as e:
                speak("Sorry sir, I am unable to play the requested video on YouTube right now.")
                print(f"YouTube Play Error: {e}")



        # ... (Previous elif blocks)

        # 7. Create Note (To-Do List/Reminder)
        elif 'create a note' in command or 'make a note' in command or 'remember this' in command or 'write this down' in command:
            
            speak("Understood, Sir. What should I write down?")
            
            # User se naya input suno, jo note ka content hoga
            note_content = listen_command()
            
            if note_content != "none":
                
                # User ko sunaya gaya note ka content wapas bol kar confirm karo
                speak(f"You want me to save this: {note_content}. Is that correct?")
                
                # Confirmation ke liye dobara suno
                confirmation = listen_command()
                
                if 'yes' in confirmation or 'correct' in confirmation or 'save it' in confirmation:
                    # Note ko file mein save karo
                    success = create_note(note_content)
                    if success:
                        speak("Note successfully saved, Sir.")
                    else:
                        speak("I am sorry, Sir. I could not save the note due to a file error.")
                else:
                    speak("Note cancelled. I am ready for the next command.")
            else:
                speak("I did not hear any content, Sir. Note cancelled.")

        
    # 8. Show Notes/Lists Logic (Fixed)
        elif 'show my notes' in command or 'what did i write' in command or 'show my list' in command:
            speak("Here are your saved notes, Sir.")
            
            notes = show_notes()
            
            # Print to console for easy viewing
            print("\n--- SAVED NOTES ---\n" + notes + "\n-------------------\n")
            
            if "No notes found" in notes:
                 speak(notes)
            
            # Calculate num_entries outside the f-string to avoid SyntaxError
            num_entries = len(notes.split('\n')) - 1
            
            if num_entries > 5:
                speak(f"You have {num_entries} entries. Showing the list in the console.")
            else:
                speak(notes) # Agar chhota content hai, toh bol kar sunao


        #` 9. Weather Report`
        elif 'weather' in command or 'temperature' in command or 'weather report' in command or "mousam" in command or "taapman" in command:
            speak(f"Fetching weather report for {CITY_NAME}, Sir.")
            weather_report = get_weather()
            speak(weather_report)


        #  4. if a command was heard but not recognized
        elif command and command != "none":
            speak("I am sorry sir , I do not have a defined action for that command.")
#code idhar se run hoga 



if __name__ == "__main__":
    execute_jarvis()






    