import speech_recognition as sr
import pyttsx3
from googletrans import Translator #google translate api

#initialize text-to-speech engine
def peak(text, language="en"):
    engine = pyttsx3.init()
    engine.setProperty('rate',150) #speed of speech
    voices = engine.getProperty('voice')

    # set voice for english or other language if supported by pyttsx3

    if language == "en":
        engine.setProperty('voice', voices[0].id) #default english voice
    else:
        engine.setProperty('voice', voices[i].id) #fallback to another voice if available

        engine.say(text)
        engine.runAndWait()


#speech-to-text: Recongnize spoken language (english)

def speech_to_text():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("????? Please speak now in english..")
        audio = recognizer.listen(source)
        
    try:
        print("???Recognizing speech")
        text = recognizer.recognize_google(audio, language="en-US")#use english for speech recongnition

        print(f"✅ You said: {text}")
        return text
    except sr.UnknownValueError:
        print(f"❌ API Error: {e}")
    return ""


#Translate text using google translate api
def translate_tezt(text, target_language="es"):#default target language is spanish (es)
    Translator = Translator
    translation = translator.translate(text, dest=target_language)
    print(f"???? Translated text: {translation_text}")


#display language options to the user

def display_language_options():
    
    print("???? Available translation languages: ")

    print("1. Hindi (hi)")

    print("2. Tamil (ta)")

    print("3. Telugu (te)")

    print("4. Bengali (bn)")

    print("5. Marathi (mr)")

    print("6. Gujarati (gu)")

    print("7. Malayalam (ml)")

    print("8. Punjabi (pa)")

    # User selects language

    choice = input("Please select the target language number (1-8): ")

    language_dict = {

    "1": "hi",

    "2": "ta",

    "3": "te",

    "4": "bn",

    "5": "mr",

    "6": "gu",

    "7": "ml",

    "8": "pa"

    }

    return language_dict.get(choice, "es")#default to spanish if invalid input

#main function to combine all steps

def main():
    #step 1: display language options and get user's choice
    target_language = display_language_options()

    #step 2 : speech-to-text(recognizing english speech)
    original_text = speech_to_text()

    if original_text:
        #step 3 translate to selected target language
        translated_text = translated_text(original_text,target_language=target_language)

        #step 4 text-to-speech (translate output and speak it)
        speak(translated_text,language="en")#speak the translation in english
        print("✅ Translation spoken out!")


if __name__ == "__main__":
    main()
