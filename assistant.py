
# import required modules
import os
import sys
import datetime
import pyttsx3
import speech_recognition as sr
import webbrowser


#create engine for text to speech
engine = pyttsx3.init()
engine.setProperty('rate', 150)  

#speak function
def speak(text):
    print('assistant ', text)
    engine.say(text)
    engine.runAndWait()

#command taking function
def take_command():
    listner = sr.Recognizer()
    with sr.Microphone() as source:
        print("listining......")
        audio = listner.listen(source) 
        try:
            command = listner.recognize_google(audio)
            command = command.lower()
            print("you said: ", command)
            return command
        except:
            return ""

#create run assistant function
def run_assistant():
    command = take_command()

    #in command it have time word
    if 'time' in command:
        time = datetime.datetime.now().strftime('%I:%M %p')
        speak(f' The Current time is {time}')

    
    #date in command,it returns the current date
    elif 'date' in command:
        date = datetime.datetime.now().strftime('%d/%m/%Y')
        speak(f'Today is {date}')
    #open notepad
    elif 'open notepad' in command:
        speak('opening notepad')
        os.system('notepad')

    elif 'open youtube' in command:
        speak('opening youtube')
        webbrowser.open('https://www.youtube.com/') 
        
    #search for any query
    elif 'hey siri' in command:
        query = command.replace('hey siri', '')
        if query:
            url = f'https://www.google.com/search?q={query}'
            speak(f'looking for {query}')  
            webbrowser.open(url)
    elif 'bye' in command or'stop' in command:
        speak('okay bye bye')
        exit()
    else:
        speak('I am here to assist you. ask like open youtube,open notepad,time or date')

#main function
if __name__ == '__main__':
    speak('hello, I am your assistant. How can I help you?')
    while True:
        run_assistant()        

       
        

    







