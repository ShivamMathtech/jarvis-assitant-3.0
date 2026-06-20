"""
Voice Engine Module - Handles text-to-speech and speech recognition
"""

import pyttsx3
import threading
import queue

class VoiceEngine:
    def __init__(self):
        self.engine = None
        self.speech_queue = queue.Queue()
        self.speaking = False
        self._init_engine()
        self._start_speech_thread()

    def _init_engine(self):
        """Initialize text-to-speech engine"""
        try:
            self.engine = pyttsx3.init()
            self.engine.setProperty('rate', 175)
            self.engine.setProperty('volume', 0.9)

            # Try to set a good voice
            voices = self.engine.getProperty('voices')
            for voice in voices:
                if 'english' in voice.name.lower() or 'david' in voice.name.lower() or 'zira' in voice.name.lower():
                    self.engine.setProperty('voice', voice.id)
                    break
        except Exception as e:
            print(f"[VoiceEngine] TTS initialization error: {e}")
            self.engine = None

    def _start_speech_thread(self):
        """Start background speech thread"""
        def speech_worker():
            while True:
                text = self.speech_queue.get()
                if text is None:
                    break
                self._speak_sync(text)
                self.speech_queue.task_done()

        self.speech_thread = threading.Thread(target=speech_worker, daemon=True)
        self.speech_thread.start()

    def _speak_sync(self, text):
        """Synchronous speech (called from worker thread)"""
        if self.engine:
            try:
                self.speaking = True
                self.engine.say(text)
                self.engine.runAndWait()
                self.speaking = False
            except Exception as e:
                print(f"[VoiceEngine] Speech error: {e}")
                self.speaking = False

    def speak(self, text):
        """Queue text for speech"""
        if text and self.engine:
            self.speech_queue.put(text)

    def stop(self):
        """Stop current speech"""
        if self.engine:
            try:
                self.engine.stop()
            except:
                pass

    def set_rate(self, rate):
        """Set speech rate"""
        if self.engine:
            self.engine.setProperty('rate', rate)

    def set_volume(self, volume):
        """Set speech volume"""
        if self.engine:
            self.engine.setProperty('volume', max(0.0, min(1.0, volume)))

    def get_voices(self):
        """Get available voices"""
        if self.engine:
            return [{'id': v.id, 'name': v.name, 'lang': v.languages} for v in self.engine.getProperty('voices')]
        return []
