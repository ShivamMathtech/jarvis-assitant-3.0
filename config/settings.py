"""
JARVIS Configuration Settings
"""

import os
from pathlib import Path

# Base paths
BASE_DIR = Path(__file__).parent.parent
STATIC_DIR = BASE_DIR / 'static'
TEMPLATES_DIR = BASE_DIR / 'templates'

# Server settings
HOST = os.getenv('JARVIS_HOST', '0.0.0.0')
PORT = int(os.getenv('JARVIS_PORT', 5000))
DEBUG = os.getenv('JARVIS_DEBUG', 'False').lower() == 'true'

# Voice settings
VOICE_ENABLED = True
VOICE_RATE = 175  # Words per minute
VOICE_VOLUME = 0.9  # 0.0 to 1.0
WAKE_WORD = 'jarvis'
CONFIDENCE_THRESHOLD = 0.7

# System settings
AUTO_OPEN_BROWSER = True
SYSTEM_STATS_INTERVAL = 3  # seconds
MAX_CHAT_HISTORY = 100

# Security
ALLOWED_COMMANDS = [
    'open', 'close', 'volume', 'brightness', 'screenshot',
    'shutdown', 'restart', 'sleep', 'lock', 'wifi', 'bluetooth',
    'type', 'click', 'scroll', 'minimize', 'maximize', 'close_window',
    'switch', 'play', 'pause', 'next', 'previous', 'mute',
    'search', 'weather', 'time', 'date', 'calculator', 'notepad',
    'terminal', 'file_manager', 'system_info', 'processes', 'kill',
    'empty_trash', 'create_folder', 'delete', 'copy', 'move', 'rename',
    'list', 'read', 'write', 'run', 'notify', 'battery', 'cpu',
    'memory', 'disk', 'network', 'ip', 'ping', 'download', 'calculate',
    'timer', 'alarm', 'reminder', 'dictate', 'translate', 'dictionary',
    'joke', 'quote', 'news', 'define'
]

DANGEROUS_COMMANDS = ['shutdown', 'restart', 'sleep', 'lock', 'kill', 'delete', 'empty_trash']
CONFIRM_DANGEROUS = True

# Logging
LOG_LEVEL = os.getenv('JARVIS_LOG_LEVEL', 'INFO')
LOG_FILE = BASE_DIR / 'logs' / 'jarvis.log'
