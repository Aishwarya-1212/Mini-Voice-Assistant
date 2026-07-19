# Mini-Voice-Assistant
This is a Python-based voice assistant that uses SpeechRecognition and pyttsx3 for speech interaction. It supports voice commands to play YouTube videos, retrieve the current date and time, search Wikipedia, and access predefined contact and account information through natural language processing.

Basic Voice Assistant
Overview

Basic Voice Assistant is a Python-based desktop application that enables users to interact with their computer using voice commands. The application captures spoken input through the system microphone, converts speech into text using Google's Speech Recognition service, processes the recognized command, and responds with synthesized speech using the pyttsx3 text-to-speech engine.

The assistant is designed as a beginner-friendly project to demonstrate the integration of speech recognition, natural language command processing, web automation, and information retrieval using Python.

Features:
Captures voice commands using the system microphone.
Converts speech to text using the SpeechRecognition library.
Responds with natural voice output using pyttsx3.
Plays requested songs or videos on YouTube using PyWhatKit.
Announces the current system date.
Announces the current system time.
Retrieves short summaries from Wikipedia.
Retrieves predefined phone numbers using voice commands.
Retrieves predefined account numbers from a local database (dictionary).
Continuously listens for commands until the program is terminated.
Technologies Used:
Python 3
SpeechRecognition
PyAudio
pyttsx3
PyWhatKit
Wikipedia API
datetime
How It Works:
Initializes the microphone and calibrates it for ambient noise.
Listens for the user's voice command.
Converts the recorded speech into text using Google's Speech Recognition API.
Identifies the requested command using keyword-based matching.
Executes the corresponding action (play media, retrieve information, announce date/time, etc.).
Converts the response into speech and plays it through the speakers.
Supported Voice Commands

Examples of commands include:

Play Believer
What is today's date?
What is the time?
Who is Alan Turing?
What is Ravi's phone number?
What is Raja's account number?
