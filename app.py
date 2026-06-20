#!/usr/bin/env python3
"""
J.A.R.V.I.S. - Just A Rather Very Intelligent System
Production-Grade Voice-Controlled System Assistant
Version: 3.0.0
"""

import os
import sys
import json
import time
import threading
import subprocess
import webbrowser
import platform
import psutil
import requests
import pyttsx3
import speech_recognition as sr
from datetime import datetime
from flask import Flask, render_template, jsonify, request, Response
from flask_cors import CORS
from flask_socketio import SocketIO, emit

# Import custom modules
from modules.system_control import SystemController
from modules.voice_engine import VoiceEngine
from modules.command_parser import CommandParser
from modules.ai_brain import AIBrain

app = Flask(__name__)
CORS(app)
socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

# Global state
jarvis_state = {
    'active': False,
    'listening': False,
    'processing': False,
    'last_command': '',
    'system_stats': {},
    'chat_history': [],
    'voice_enabled': True,
    'wake_word': 'jarvis',
    'confidence_threshold': 0.7
}

# Initialize components
system_controller = SystemController()
voice_engine = VoiceEngine()
command_parser = CommandParser()
ai_brain = AIBrain()

class JARVISCore:
    def __init__(self):
        self.recognizer = sr.Recognizer()
        self.microphone = sr.Microphone()
        self.is_running = False
        self.listen_thread = None
        self._calibrate_microphone()

    def _calibrate_microphone(self):
        """Calibrate microphone for ambient noise"""
        try:
            with self.microphone as source:
                self.recognizer.adjust_for_ambient_noise(source, duration=2)
            print("[JARVIS] Microphone calibrated successfully")
        except Exception as e:
            print(f"[JARVIS] Microphone calibration warning: {e}")

    def start_listening(self):
        """Start continuous voice listening"""
        if self.is_running:
            return
        self.is_running = True
        self.listen_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.listen_thread.start()
        jarvis_state['active'] = True
        jarvis_state['listening'] = True
        voice_engine.speak("JARVIS online. Awaiting your command, sir.")
        socketio.emit('status_update', {'status': 'online', 'listening': True})

    def stop_listening(self):
        """Stop voice listening"""
        self.is_running = False
        jarvis_state['listening'] = False
        socketio.emit('status_update', {'status': 'offline', 'listening': False})

    def _listen_loop(self):
        """Main listening loop"""
        while self.is_running:
            try:
                with self.microphone as source:
                    socketio.emit('listening_state', {'state': 'listening'})
                    audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)

                socketio.emit('listening_state', {'state': 'processing'})

                try:
                    text = self.recognizer.recognize_google(audio, language='en-US')
                    confidence = getattr(self.recognizer, 'confidence', 0.8)

                    if confidence >= jarvis_state['confidence_threshold']:
                        self._process_voice_command(text)
                except sr.UnknownValueError:
                    pass
                except sr.RequestError as e:
                    socketio.emit('error', {'message': f'Speech service error: {e}'})

            except Exception as e:
                if self.is_running:
                    print(f"[JARVIS] Listen error: {e}")
                time.sleep(0.5)

    def _process_voice_command(self, command_text):
        """Process recognized voice command"""
        jarvis_state['last_command'] = command_text
        jarvis_state['processing'] = True

        # Add to chat history
        jarvis_state['chat_history'].append({
            'type': 'user',
            'text': command_text,
            'timestamp': datetime.now().isoformat()
        })

        socketio.emit('command_received', {'command': command_text})
        socketio.emit('chat_message', {'sender': 'user', 'text': command_text})

        # Parse and execute command
        response = command_parser.parse_and_execute(command_text, system_controller)

        # If no system command matched, use AI brain
        if not response:
            response = ai_brain.generate_response(command_text)

        # Add response to history
        jarvis_state['chat_history'].append({
            'type': 'jarvis',
            'text': response,
            'timestamp': datetime.now().isoformat()
        })

        # Speak response if voice enabled
        if jarvis_state['voice_enabled']:
            voice_engine.speak(response)

        socketio.emit('chat_message', {'sender': 'jarvis', 'text': response})
        jarvis_state['processing'] = False
        socketio.emit('listening_state', {'state': 'listening'})

# Initialize JARVIS core
jarvis_core = JARVISCore()

# ==================== FLASK ROUTES ====================

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/status')
def get_status():
    return jsonify({
        'active': jarvis_state['active'],
        'listening': jarvis_state['listening'],
        'processing': jarvis_state['processing'],
        'voice_enabled': jarvis_state['voice_enabled'],
        'system': platform.system(),
        'version': '3.0.0'
    })

@app.route('/api/system-stats')
def get_system_stats():
    stats = {
        'cpu_percent': psutil.cpu_percent(interval=1),
        'memory': {
            'total': round(psutil.virtual_memory().total / (1024**3), 2),
            'used': round(psutil.virtual_memory().used / (1024**3), 2),
            'percent': psutil.virtual_memory().percent
        },
        'disk': {
            'total': round(psutil.disk_usage('/').total / (1024**3), 2),
            'used': round(psutil.disk_usage('/').used / (1024**3), 2),
            'percent': psutil.disk_usage('/').percent
        },
        'network': {
            'sent': round(psutil.net_io_counters().bytes_sent / (1024**2), 2),
            'recv': round(psutil.net_io_counters().bytes_recv / (1024**2), 2)
        },
        'battery': None,
        'temperature': None
    }

    # Battery info
    if hasattr(psutil, 'sensors_battery'):
        battery = psutil.sensors_battery()
        if battery:
            stats['battery'] = {
                'percent': battery.percent,
                'plugged': battery.power_plugged
            }

    # Temperature (Linux/Windows)
    if hasattr(psutil, 'sensors_temperatures'):
        temps = psutil.sensors_temperatures()
        if temps:
            stats['temperature'] = temps

    jarvis_state['system_stats'] = stats
    return jsonify(stats)

@app.route('/api/command', methods=['POST'])
def execute_command():
    data = request.json
    command = data.get('command', '')

    if not command:
        return jsonify({'error': 'No command provided'}), 400

    jarvis_state['last_command'] = command
    jarvis_state['chat_history'].append({
        'type': 'user',
        'text': command,
        'timestamp': datetime.now().isoformat()
    })

    socketio.emit('chat_message', {'sender': 'user', 'text': command})

    # Execute command
    response = command_parser.parse_and_execute(command, system_controller)
    if not response:
        response = ai_brain.generate_response(command)

    jarvis_state['chat_history'].append({
        'type': 'jarvis',
        'text': response,
        'timestamp': datetime.now().isoformat()
    })

    if jarvis_state['voice_enabled']:
        voice_engine.speak(response)

    socketio.emit('chat_message', {'sender': 'jarvis', 'text': response})

    return jsonify({'success': True, 'response': response})

@app.route('/api/voice/toggle', methods=['POST'])
def toggle_voice():
    jarvis_state['voice_enabled'] = not jarvis_state['voice_enabled']
    return jsonify({'voice_enabled': jarvis_state['voice_enabled']})

@app.route('/api/voice/start', methods=['POST'])
def start_voice():
    jarvis_core.start_listening()
    return jsonify({'status': 'started'})

@app.route('/api/voice/stop', methods=['POST'])
def stop_voice():
    jarvis_core.stop_listening()
    return jsonify({'status': 'stopped'})

@app.route('/api/chat/history')
def get_chat_history():
    return jsonify(jarvis_state['chat_history'])

@app.route('/api/chat/clear', methods=['POST'])
def clear_chat():
    jarvis_state['chat_history'] = []
    return jsonify({'success': True})

# ==================== SOCKET.IO EVENTS ====================

@socketio.on('connect')
def handle_connect():
    emit('connected', {'message': 'Connected to JARVIS'})

@socketio.on('disconnect')
def handle_disconnect():
    pass

@socketio.on('text_command')
def handle_text_command(data):
    command = data.get('command', '')
    if command:
        execute_command()

# ==================== MAIN ====================

if __name__ == '__main__':
    print("=" * 60)
    print("J.A.R.V.I.S. System v3.0.0")
    print("Production-Grade Voice-Controlled Assistant")
    print("=" * 60)
    print("Starting server on http://localhost:5000")
    print("Press Ctrl+C to stop")
    print("=" * 60)

    # Open browser automatically
    webbrowser.open('http://localhost:5000')

    socketio.run(app, host='0.0.0.0', port=5000, debug=False, use_reloader=False)
