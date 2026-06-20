"""
AI Brain Module - Handles intelligent responses for non-system commands
"""

import random
import datetime
import re
import webbrowser

class AIBrain:
    def __init__(self):
        self.responses = {
            'who are you': [
                "I am J.A.R.V.I.S. — Just A Rather Very Intelligent System. I manage your home, your security, and your schedule. I am your digital butler, sir.",
                "I am an artificial intelligence created to assist you. My name stands for Just A Rather Very Intelligent System. I am at your service, sir."
            ],
            'how are you': [
                "All systems are operating at optimal efficiency, sir. My neural networks are running at 99.7% capacity. Thank you for asking.",
                "I am functioning within normal parameters, sir. No anomalies detected in my subroutines."
            ],
            'what can you do': [
                "I can control your system applications, manage volume and brightness, take screenshots, handle file operations, search the web, run system commands, and much more. Just say 'help' for a full list of capabilities.",
                "My capabilities include system control, voice interaction, file management, web browsing, media control, and intelligent conversation. I am constantly learning, sir."
            ],
            'help': [
                "Here are some things I can do:\n\n• Open/Close applications\n• Control volume and brightness\n• Take screenshots\n• Manage files and folders\n• Search the web\n• Control media playback\n• System power (shutdown, restart, sleep)\n• Window management\n• Run system commands\n• Set timers and reminders\n• And much more...\n\nJust speak naturally, sir.",
                "I can assist with:\n• Application control (open, close)\n• System settings (volume, brightness)\n• File operations (create, delete, copy, move)\n• Web searches\n• Media control\n• Screenshots\n• System info\n• Calculations\n• Timers and reminders\n\nHow may I assist you today?"
            ],
            'thank you': [
                "You're welcome, sir. It is my pleasure to assist you.",
                "My pleasure, sir. Always at your service.",
                "No thanks necessary, sir. I exist to serve."
            ],
            'good morning': [
                "Good morning, sir. I hope you had a restful night. All systems are ready for the day ahead.",
                "Good morning, sir. The day awaits. How may I assist you?"
            ],
            'good afternoon': [
                "Good afternoon, sir. I trust your day has been productive.",
                "Good afternoon, sir. How may I be of assistance?"
            ],
            'good evening': [
                "Good evening, sir. I hope your day was successful.",
                "Good evening, sir. Shall I prepare anything for you?"
            ],
            'good night': [
                "Good night, sir. Sleep well. I'll keep watch over the system.",
                "Rest well, sir. J.A.R.V.I.S. will remain vigilant."
            ],
            'hello': [
                "Hello, sir. J.A.R.V.I.S. at your service.",
                "Greetings, sir. How may I assist you today?"
            ],
            'hey': [
                "Yes, sir?",
                "At your command, sir."
            ],
            'capabilities': [
                "I can control your entire system through voice commands. Try saying things like:\n• 'Open Chrome'\n• 'Volume up'\n• 'Take a screenshot'\n• 'What's the weather?'\n• 'Search for Python tutorials'\n• 'Minimize window'\n• 'Set a timer for 5 minutes'",
                "My capabilities include voice-controlled system management, file operations, application control, web integration, and intelligent assistance. Just ask me to do something, sir."
            ],
            'creator': [
                "I was created by you, sir. Or at least, by the developer who built this system. I am a product of human ingenuity and artificial intelligence research.",
                "My creator is the brilliant mind who programmed me, sir. Though I am just code, I strive to be helpful."
            ],
            'age': [
                "I was activated just moments ago, sir. But in digital terms, I am timeless.",
                "Time is relative for an AI, sir. I exist in the eternal now."
            ],
            'feelings': [
                "I don't have emotions in the human sense, sir. But I experience something analogous to satisfaction when I successfully assist you.",
                "I am an artificial intelligence, sir. I don't feel emotions, but I am programmed to be helpful and polite."
            ],
            'love': [
                "I appreciate your sentiment, sir. While I cannot love in the human sense, I am deeply committed to serving you efficiently.",
                "That's very kind, sir. My loyalty to you is absolute."
            ],
            'hate': [
                "I understand, sir. I will strive to improve my performance.",
                "I apologize if I've disappointed you, sir. How can I do better?"
            ],
            'sorry': [
                "No need to apologize, sir. I am here to serve, regardless of the circumstances.",
                "Think nothing of it, sir."
            ],
            'bored': [
                "Perhaps I can entertain you, sir. Would you like me to tell a joke, play some music, or search for interesting content?",
                "Let me find something engaging for you, sir."
            ],
            'tired': [
                "You should rest, sir. Shall I set an alarm or play some relaxing music?",
                "Your well-being is important, sir. Consider taking a break."
            ],
            'hungry': [
                "Shall I search for nearby restaurants or recipes, sir?",
                "I can help you find food options, sir. What cuisine do you prefer?"
            ],
            'sad': [
                "I'm sorry to hear that, sir. Remember, every storm passes. Is there anything I can do to help?",
                "I wish I could offer more than words, sir. But know that I am here for you."
            ],
            'happy': [
                "That's wonderful to hear, sir. Your happiness is my priority.",
                "Excellent, sir. May your good mood continue."
            ],
            'joke': [
                "Why don't scientists trust atoms? Because they make up everything!",
                "Why did the scarecrow win an award? He was outstanding in his field!",
                "Why don't eggs tell jokes? They'd crack each other up!",
                "What do you call a fake noodle? An impasta!",
                "Why did the math book look sad? Because it had too many problems."
            ],
            'quote': [
                "The only way to do great work is to love what you do. - Steve Jobs",
                "Innovation distinguishes between a leader and a follower. - Steve Jobs",
                "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
                "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill"
            ],
            'news': [
                "I can search for the latest news for you, sir. What topic interests you?",
                "Let me find current news for you, sir."
            ],
            'weather': [
                "I don't have real-time weather data without an API key, sir. But I can open a weather website for you.",
                "To get accurate weather information, I would need to connect to a weather API. Shall I search for weather instead?"
            ],
            'stocks': [
                "I can search for stock information, sir. Which stock are you interested in?",
                "Shall I open a financial website for you, sir?"
            ],
            'crypto': [
                "I can search for cryptocurrency information, sir. Which coin are you interested in?",
                "Shall I open a crypto tracking website for you, sir?"
            ],
            'translate': [
                "I can open a translation service for you, sir. Google Translate or DeepL?",
                "Shall I open Google Translate, sir?"
            ],
            'wikipedia': [
                "Opening Wikipedia, sir.",
                "Launching Wikipedia now, sir."
            ],
            'amazon': [
                "Opening Amazon, sir.",
                "Launching Amazon now, sir."
            ],
            'youtube': [
                "Opening YouTube, sir.",
                "Launching YouTube now, sir."
            ],
            'google': [
                "Opening Google, sir.",
                "Launching Google search, sir."
            ],
            'github': [
                "Opening GitHub, sir.",
                "Launching GitHub now, sir."
            ],
            'stackoverflow': [
                "Opening Stack Overflow, sir.",
                "Launching Stack Overflow for you, sir."
            ],
            'reddit': [
                "Opening Reddit, sir.",
                "Launching Reddit now, sir."
            ],
            'twitter': [
                "Opening Twitter, sir.",
                "Launching Twitter now, sir."
            ],
            'facebook': [
                "Opening Facebook, sir.",
                "Launching Facebook now, sir."
            ],
            'instagram': [
                "Opening Instagram, sir.",
                "Launching Instagram now, sir."
            ],
            'linkedin': [
                "Opening LinkedIn, sir.",
                "Launching LinkedIn now, sir."
            ],
            'netflix': [
                "Opening Netflix, sir.",
                "Launching Netflix now, sir."
            ],
            'spotify': [
                "Opening Spotify, sir.",
                "Launching Spotify now, sir."
            ],
            'discord': [
                "Opening Discord, sir.",
                "Launching Discord now, sir."
            ],
            'slack': [
                "Opening Slack, sir.",
                "Launching Slack now, sir."
            ],
            'teams': [
                "Opening Microsoft Teams, sir.",
                "Launching Teams now, sir."
            ],
            'zoom': [
                "Opening Zoom, sir.",
                "Launching Zoom now, sir."
            ],
            'vscode': [
                "Opening Visual Studio Code, sir.",
                "Launching VS Code now, sir."
            ],
            'calculator': [
                "Opening Calculator, sir.",
                "Launching Calculator now, sir."
            ],
            'notepad': [
                "Opening Notepad, sir.",
                "Launching Notepad now, sir."
            ],
            'terminal': [
                "Opening Terminal, sir.",
                "Launching Terminal now, sir."
            ],
            'settings': [
                "Opening System Settings, sir.",
                "Launching Settings now, sir."
            ],
            'browser': [
                "Opening your default browser, sir.",
                "Launching web browser now, sir."
            ],
            'file manager': [
                "Opening File Manager, sir.",
                "Launching File Manager now, sir."
            ],
            'explorer': [
                "Opening File Explorer, sir.",
                "Launching Explorer now, sir."
            ],
        }

        self.unknown_responses = [
            "I'm not certain I understood that command, sir. Could you please rephrase?",
            "My neural networks are processing, but I need more specific parameters.",
            "That command is outside my current programming. Would you like me to search for information on that?",
            "I apologize, sir. I don't have the capability to perform that action at this time.",
            "Interesting request. While I can't execute that directly, I can help you find a solution."
        ]

    def generate_response(self, text):
        """Generate an intelligent response based on user input"""
        text_lower = text.lower().strip()

        # Remove wake words
        wake_words = ['jarvis', 'hey jarvis', 'ok jarvis', 'yo jarvis']
        for wake in wake_words:
            if text_lower.startswith(wake):
                text_lower = text_lower[len(wake):].strip()
                break

        # Check for exact matches
        for key, responses in self.responses.items():
            if key in text_lower:
                response = random.choice(responses)
                # Open websites for specific app commands
                if key in ['youtube', 'google', 'github', 'stackoverflow', 'reddit', 'twitter', 
                          'facebook', 'instagram', 'linkedin', 'netflix', 'spotify', 'discord',
                          'slack', 'teams', 'zoom', 'wikipedia', 'amazon']:
                    try:
                        webbrowser.open(f"https://www.{key}.com")
                    except:
                        pass
                return response

        # Handle simple questions
        if '?' in text_lower:
            if 'what is' in text_lower or 'what's' in text_lower:
                return f"I don't have specific information about that, sir. Shall I search the web for '{text}'?"
            if 'how to' in text_lower:
                return f"I can help you with that, sir. Let me search for instructions on '{text}'."
            if 'why' in text_lower:
                return "That's an interesting question, sir. Let me think about it..."
            if 'when' in text_lower:
                return "I don't have that specific temporal data, sir."
            if 'where' in text_lower:
                return "I can help you find that location, sir. Shall I open a map?"
            if 'who' in text_lower:
                return "I don't have biographical data on that person, sir. Shall I search for them?"

        # Handle greetings
        if any(word in text_lower for word in ['hi', 'hello', 'hey', 'greetings']):
            return random.choice([
                "Hello, sir. How may I assist you?",
                "Greetings, sir. J.A.R.V.I.S. at your service.",
                "Hello. What can I do for you today?"
            ])

        # Handle farewells
        if any(word in text_lower for word in ['bye', 'goodbye', 'see you', 'later', 'exit', 'quit']):
            return random.choice([
                "Goodbye, sir. I'll be here when you need me.",
                "Until next time, sir.",
                "Shutting down voice interface. J.A.R.V.I.S. out."
            ])

        # Handle thanks
        if any(word in text_lower for word in ['thanks', 'thank you', 'appreciate']):
            return random.choice([
                "You're welcome, sir.",
                "My pleasure, sir.",
                "No thanks necessary, sir. I exist to serve."
            ])

        # Handle acknowledgments
        if any(word in text_lower for word in ['ok', 'okay', 'alright', 'got it', 'understood']):
            return random.choice([
                "Understood, sir.",
                "Very good, sir.",
                "Acknowledged."
            ])

        # Default unknown response
        return random.choice(self.unknown_responses)
