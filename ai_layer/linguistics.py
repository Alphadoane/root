import pyttsx3
import speech_recognition as sr
from deep_translator import GoogleTranslator
import threading
import queue
import time
import os
import asyncio
import edge_tts
import subprocess
import hashlib

class LinguisticsModule:
    def __init__(self, logger=None):
        self.logger = logger
        self.engine = pyttsx3.init()
        self.recognizer = sr.Recognizer()
        self.translator = GoogleTranslator(source='auto', target='en')
        
        # Neural Settings
        self.neural_voice = "en-US-GuyNeural" # Stable neural signature
        self.cache_dir = "ai_layer/tts_cache"
        if not os.path.exists(self.cache_dir):
            os.makedirs(self.cache_dir)
            
        # Configure fallback voice
        voices = self.engine.getProperty('voices')
        for voice in voices:
            if "EN-US" in voice.id.upper() or "ENGLISH" in voice.name.upper():
                self.engine.setProperty('voice', voice.id)
                break
        
        self.engine.setProperty('rate', 175)
        self.speech_queue = queue.Queue()
        self.is_speaking = False
        
        # Start background speaking thread
        self.tts_thread = threading.Thread(target=self._speech_worker, daemon=True)
        self.tts_thread.start()

    async def _generate_neural_audio(self, text, path):
        """Asynchronously generate audio using Edge-TTS."""
        communicate = edge_tts.Communicate(text, self.neural_voice)
        await communicate.save(path)

    def _play_audio_windows(self, path):
        """Plays audio using PowerShell's built-in media player to avoid heavy dependencies."""
        cmd = f"powershell -c \"(New-Object System.Windows.Media.MediaPlayer).Open('{os.path.abspath(path)}'); (New-Object System.Windows.Media.MediaPlayer).Play(); Start-Sleep -Seconds 10\""
        subprocess.run(cmd, shell=True, capture_output=True)

    def _speech_worker(self):
        """Background worker to handle TTS using Neural signature with fallback."""
        while True:
            text = self.speech_queue.get()
            if text is None: break
            
            self.is_speaking = True
            
            # Create a hash for caching
            txt_hash = hashlib.md5(text.encode()).hexdigest()
            cache_path = os.path.join(self.cache_dir, f"{txt_hash}.mp3")
            
            try:
                # Try Neural Synthesis first
                if not os.path.exists(cache_path):
                    asyncio.run(self._generate_neural_audio(text, cache_path))
                
                # Play using Windows helper
                self._play_audio_windows(cache_path)
                
            except Exception as e:
                # Fallback to local system voice if Neural/Network fails
                if self.logger:
                    self.logger.log("WARNING", "linguistics", f"Neural TTS failed, falling back to System: {e}")
                try:
                    self.engine.say(text)
                    self.engine.runAndWait()
                except Exception as ex:
                    if self.logger:
                        self.logger.log("ERROR", "linguistics", f"System TTS also failed: {ex}")
            finally:
                self.is_speaking = False
            self.speech_queue.task_done()

    def speak(self, text, wait=False):
        """Queue text to be spoken by the agent's autonomous voice."""
        if self.logger:
            self.logger.log("INFO", "linguistics", f"Speaking: {text}")
        self.speech_queue.put(text)
        if wait:
            self.speech_queue.join()

    def translate_to(self, text, target_lang='en'):
        """Translate text to another language."""
        try:
            translation = GoogleTranslator(source='auto', target=target_lang).translate(text)
            return translation
        except Exception as e:
            if self.logger:
                self.logger.log("ERROR", "linguistics", f"Translation error: {e}")
            return text

    def listen_and_translate(self, lang='en', duration=5):
        """Listen and translate using simulation fallback if device is missing."""
        try:
            with sr.Microphone() as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=1)
                audio = self.recognizer.listen(source, timeout=duration, phrase_time_limit=duration)
                text = self.recognizer.recognize_google(audio)
                return self.translate_to(text, target_lang=lang)
        except Exception as e:
            if self.logger:
                self.logger.log("DEBUG", "linguistics", f"Hearing restricted: {e}")
            return None

    def global_interaction(self, input_text, source_lang='auto'):
        eng_text = self.translate_to(input_text, target_lang='en')
        return eng_text
