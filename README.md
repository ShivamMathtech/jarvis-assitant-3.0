# J.A.R.V.I.S. v3.0 — Production-Grade Voice-Controlled System Assistant

<p align="center">
  <img src="https://img.shields.io/badge/Version-3.0.0-blue?style=for-the-badge&color=00d4ff" />
  <img src="https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&color=3776ab" />
  <img src="https://img.shields.io/badge/Flask-2.3+-blue?style=for-the-badge&color=000000" />
  <img src="https://img.shields.io/badge/License-MIT-green?style=for-the-badge" />
  <img src="https://img.shields.io/badge/Platform-Windows%20|%20Linux%20|%20macOS-blue?style=for-the-badge" />
</p>

<h1 align="center">Just A Rather Very Intelligent System</h1>

<p align="center">
  <b>A production-ready, voice-controlled AI assistant that actually controls your computer through natural language commands.</b>
</p>

<p align="center">
  <img src="https://via.placeholder.com/800x450/0a0e17/00d4ff?text=J.A.R.V.I.S.+System+Interface" alt="JARVIS Interface" />
</p>

---

## Table of Contents

- [Features](#features)
- [Screenshots](#screenshots)
- [System Requirements](#system-requirements)
- [Installation](#installation)
  - [Windows](#windows)
  - [Linux](#linux)
  - [macOS](#macos)
- [Quick Start](#quick-start)
- [Voice Commands Reference](#voice-commands-reference)
- [Text Commands](#text-commands)
- [Architecture](#architecture)
- [API Documentation](#api-documentation)
- [Configuration](#configuration)
- [Troubleshooting](#troubleshooting)
- [Safety & Security](#safety--security)
- [Development](#development)
- [Changelog](#changelog)
- [License](#license)

---

## Features

### Voice Control
- **Wake Word Detection** — Say "Hey JARVIS" to activate hands-free mode
- **Real-time Speech Recognition** — Powered by Google Speech Recognition API with continuous listening
- **Text-to-Speech** — JARVIS speaks back with a natural, professional voice
- **Voice Wave Visualization** — Animated audio waveform feedback during listening
- **Continuous Listening Mode** — Hands-free operation with automatic command detection

### System Control (50+ Commands)
| Category | Capabilities |
|----------|-------------|
| **Applications** | Open/close any application by name (Chrome, VS Code, Spotify, etc.) |
| **Volume & Audio** | Adjust volume, mute/unmute, control media playback |
| **Display** | Adjust screen brightness up/down |
| **Power Management** | Shutdown, restart, sleep, lock screen |
| **Screenshots** | Capture and save screenshots instantly |
| **Window Management** | Minimize, maximize, close, switch between windows |
| **Mouse & Keyboard** | Simulate clicks, scroll, type text automatically |
| **File Operations** | Create folders, copy, move, rename, delete files |
| **System Info** | Real-time CPU, RAM, disk, network, battery stats |
| **Process Management** | List running processes, kill by name or PID |
| **Web Integration** | Search Google, open any website |
| **Utilities** | Calculator, timers, reminders, clipboard operations |

### Futuristic HUD Interface
- **Sci-Fi Design** — Cyan neon theme with glassmorphism panels
- **Animated Core** — Spinning rings with pulsing center orb
- **Live System Metrics** — Real-time CPU, memory, disk, network graphs
- **Activity Log** — Timestamped system event tracking
- **Quick Action Buttons** — One-click common commands
- **Command Suggestions** — Auto-complete as you type
- **Responsive Layout** — Adapts to different screen sizes

### Intelligent AI Brain
- **Natural Language Understanding** — Parse complex, conversational commands
- **Context-Aware Responses** — Professional, polite, and helpful personality
- **50+ Conversation Topics** — Jokes, quotes, weather, news, definitions
- **Fallback Handling** — Graceful responses for unrecognized commands

---

## Screenshots

### Main Interface
```
┌─────────────────────────────────────────────────────────────────┐
│  [J] J.A.R.V.I.S.          ● System Online      14:32:18   v3.0│
├──────────┬──────────────────────────────┬───────────────────────┤
│ SYSTEM   │                              │ ACTIVITY LOG          │
│ METRICS  │    ◉  ◎  ○                   │ 14:32:15 System init  │
│          │   Voice Core                 │ 14:32:16 Neural net   │
│ CPU: 12% │   Listening...               │ 14:32:17 Security on  │
│ MEM: 45% │                              │                       │
│ DISK: 60%│   ━━━━━━━━━━━━━━━            │ QUICK COMMANDS        │
│ NET: 2MB │   Waveform Visualization     │ [Chrome] [Notepad]   │
│          │                              │ [Screenshot] [Info]   │
│ Battery  │                              │ [Vol+] [Vol-] [Time]  │
│ 85% ⚡   │  Chat Area                   │ [Calc] [Terminal]     │
│          │  ─────────────────           │ [Files] [Battery]     │
│ Uptime   │  JARVIS: Welcome back...    │                       │
│ 00:05:23 │  You: Open Chrome            │                       │
│          │  JARVIS: Opening Chrome...   │                       │
├──────────┴──────────────────────────────┴───────────────────────┤
│  🎤  [Enter command or say 'Hey JARVIS'...]  🔊  ➤            │
└─────────────────────────────────────────────────────────────────┘
```

---

## System Requirements

### Minimum Requirements
- **OS**: Windows 10/11, macOS 10.15+, or Linux (Ubuntu 18.04+)
- **Python**: 3.8 or higher
- **RAM**: 4 GB
- **Storage**: 200 MB free space
- **Microphone**: Built-in or external (for voice commands)
- **Speakers**: For voice output
- **Browser**: Chrome, Firefox, Edge, or Safari

### Recommended
- **OS**: Windows 11, Ubuntu 22.04, or macOS 13+
- **Python**: 3.11+
- **RAM**: 8 GB
- **Internet**: Required for speech recognition and web searches

---

## Installation

### Option 1: Quick Install (All Platforms)

```bash
# 1. Extract the ZIP file
# 2. Open terminal in the extracted folder
# 3. Run the startup script
```

### Option 2: Manual Installation

#### Windows

```powershell
# 1. Install Python 3.8+ from https://python.org
# 2. Extract jarvis_system_v3.zip
# 3. Open PowerShell in the extracted folder

# Install dependencies
pip install -r requirements.txt

# If PyAudio fails, install it separately:
pip install pipwin
pipwin install pyaudio

# Run JARVIS
python app.py
# Or double-click: start.bat
```

#### Linux (Ubuntu/Debian)

```bash
# 1. Install system dependencies
sudo apt-get update
sudo apt-get install -y python3 python3-pip python3-venv portaudio19-dev espeak

# 2. Extract and navigate
unzip jarvis_system_v3.zip
cd jarvis_system

# 3. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 4. Install Python dependencies
pip install -r requirements.txt

# 5. Run JARVIS
python app.py
# Or: ./start.sh
```

#### Linux (Fedora/RHEL)

```bash
sudo dnf install python3 python3-pip portaudio-devel espeak
# Then follow Ubuntu steps above
```

#### macOS

```bash
# 1. Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# 2. Install dependencies
brew install python portaudio

# 3. Extract and navigate
unzip jarvis_system_v3.zip
cd jarvis_system

# 4. Create virtual environment
python3 -m venv venv
source venv/bin/activate

# 5. Install Python dependencies
pip install -r requirements.txt

# 6. Run JARVIS
python app.py
# Or: ./start.sh
```

---

## Quick Start

### 1. Start the Server
```bash
python app.py
```

Output:
```
============================================================
J.A.R.V.I.S. System v3.0
Production-Grade Voice-Controlled Assistant
============================================================
Starting server on http://localhost:5000
Press Ctrl+C to stop
============================================================
```

### 2. Open the Interface
The browser opens automatically. If not, navigate to:
```
http://localhost:5000
```

### 3. Activate Voice Control
- **Click the microphone button** or the center orb
- **Or say "Hey JARVIS"** (if wake word is enabled)
- The orb will pulse and waveform will animate when listening

### 4. Give a Command
Try these:
- "Open Chrome"
- "What is the time?"
- "Take a screenshot"
- "Volume up"
- "Tell me a joke"

---

## Voice Commands Reference

### Application Control
```
"Open [application name]"           → Open any installed app
"Launch [application]"                → Same as open
"Close [application]"                 → Close running app
"Kill process [name]"                 → Force close app

Supported apps: Chrome, Firefox, Edge, VS Code, Notepad, Calculator,
Terminal, Spotify, VLC, Discord, Slack, Teams, Zoom, and 100+ more.
```

### Volume & Audio
```
"Volume up"                           → Increase volume 10%
"Volume down"                         → Decrease volume 10%
"Volume [number]"                     → Set volume to specific %
"Mute" / "Unmute"                     → Toggle mute
"Max volume" / "Min volume"           → Set to extremes

"Play music" / "Pause music"          → Media control
"Next track" / "Previous track"     → Skip tracks
"Stop music"                          → Stop playback
```

### Display & Brightness
```
"Brightness up"                       → Increase brightness
"Brightness down"                     → Decrease brightness
"Brightness [number]"                 → Set specific %
"Max brightness" / "Min brightness"   → Set extremes
```

### System Power
```
"Shutdown computer"                   → Shutdown in 60s (with cancel option)
"Restart computer"                    → Restart in 60s
"Sleep" / "Put computer to sleep"     → Enter sleep mode
"Lock screen" / "Lock computer"       → Lock workstation
"Cancel shutdown"                     → Abort shutdown/restart
```

### Screenshots
```
"Take a screenshot"                   → Capture screen, save to Pictures
"Capture screen"                      → Same as above
"Screen grab"                         → Same as above
```

### Window Management
```
"Minimize window"                     → Minimize current window
"Maximize window"                     → Maximize current window
"Close window"                        → Close current window
"Switch window" / "Alt tab"           → Switch to next window
```

### Mouse & Keyboard
```
"Click" / "Left click"                → Left mouse click
"Right click"                         → Right mouse click
"Double click"                        → Double left click
"Scroll up" / "Scroll down"           → Scroll wheel
"Scroll up 5 times"                   → Scroll with amount

"Type [text]"                         → Type text automatically
"Write [text]"                        → Same as type
"Enter [text]"                        → Same as type
```

### File Operations
```
"Create folder [name]"                → Create new folder
"Make folder [name]"                  → Same as create
"Delete [path]"                       → Delete file or folder
"Remove [path]"                       → Same as delete
"Copy [source] to [dest]"             → Copy file
"Move [source] to [dest]"             → Move file
"Rename [old] to [new]"               → Rename file
"List files in [path]"                → List directory contents
"Read file [path]"                    → Display file contents
"Write [content] to [path]"           → Write to file
"Empty trash"                         → Empty recycle bin
```

### System Information
```
"System info" / "Computer info"       → Full system information
"What is the time?"                   → Current time
"What is the date?"                   → Current date
"What day is it?"                     → Current day
"CPU usage"                           → CPU statistics
"Memory usage"                        → RAM statistics
"Disk usage"                          → Disk statistics
"Network info"                        → Network statistics
"Battery status"                      → Battery level and status
"IP address" / "What is my IP"      → Show IP address
"Show processes"                      → List running processes
"Kill process [name]"                 → Terminate process
```

### Web & Search
```
"Search for [query]"                  → Google search
"Google [query]"                      → Same as search
"Look up [query]"                     → Same as search
"Open [website]"                      → Open specific website

Supported: YouTube, Google, GitHub, Stack Overflow, Reddit,
Twitter, Facebook, Instagram, LinkedIn, Netflix, Spotify, etc.
```

### Utilities
```
"Calculate [expression]"              → Math calculator
"Set timer for [seconds] seconds"     → Set countdown timer
"Timer for [number] minutes"          → Set minute timer
"Set alarm for [time]"                → Set alarm
"Remind me to [task] at [time]"       → Set reminder
"Notify me [message]"                 → Desktop notification
"Run command [shell command]"         → Execute shell command
"Download [URL]"                      → Download file from URL
```

### Connectivity
```
"WiFi on" / "WiFi off"                → Toggle WiFi
"Bluetooth on" / "Bluetooth off"      → Toggle Bluetooth
"Copy [text] to clipboard"            → Copy to clipboard
"Paste from clipboard"                → Show clipboard contents
```

### Fun & Conversation
```
"Tell me a joke"                      → Random joke
"Random quote"                        → Inspirational quote
"Who are you?"                        → JARVIS introduction
"What can you do?"                  → List capabilities
"Help"                                → Show help message
"Good morning" / "Good night"         → Time-appropriate greeting
```

---

## Text Commands

You can also type commands directly in the input box:

1. Click the input field at the bottom
2. Type your command (e.g., "Open Chrome")
3. Press Enter or click the send button

**Command Suggestions**: As you type, JARVIS shows auto-complete suggestions. Click any suggestion to execute it instantly.

---

## Architecture

```
jarvis_system/
│
├── app.py                          # Main Flask application entry point
│   ├── Flask web server            # Serves the HUD interface
│   ├── Socket.IO                   # Real-time bidirectional communication
│   ├── JARVISCore                  # Voice recognition engine
│   └── API Routes                  # REST endpoints for commands
│
├── config/
│   └── settings.py                 # Configuration (voice, security, paths)
│
├── modules/
│   ├── system_control.py           # 50+ system command implementations
│   │   ├── Application control     # Open/close apps
│   │   ├── Volume/Brightness       # System settings
│   │   ├── Power management        # Shutdown, restart, sleep
│   │   ├── File operations         # CRUD operations
│   │   ├── Process management      # List, kill processes
│   │   ├── Network utilities       # IP, ping, download
│   │   └── Media control           # Playback control
│   │
│   ├── voice_engine.py             # Text-to-speech engine
│   │   ├── pyttsx3 integration     # Cross-platform TTS
│   │   ├── Voice queue             # Async speech processing
│   │   └── Voice customization     # Rate, volume, voice selection
│   │
│   ├── command_parser.py           # Natural language parser
│   │   ├── Regex patterns          # 100+ command patterns
│   │   ├── Parameter extraction    # Extract entities from text
│   │   └── Wake word handling      # "Hey JARVIS" detection
│   │
│   └── ai_brain.py                 # AI response generator
│       ├── Personality engine      # JARVIS character
│       ├── Response templates      # 200+ pre-built responses
│       ├── Context handling        # Conversation memory
│       └── Fallback logic          # Unknown command handling
│
├── templates/
│   └── index.html                  # Futuristic HUD interface
│       ├── Animated background     # Grid, glow, scan lines
│       ├── Voice core visualization # Spinning rings, waveform
│       ├── System metrics panel    # Real-time stats
│       ├── Chat interface          # Message history
│       ├── Activity log            # Event tracking
│       └── Quick actions           # One-click buttons
│
├── static/                         # CSS, JS, sound assets
│   ├── css/                        # Stylesheets
│   ├── js/                         # Client-side scripts
│   └── sounds/                     # Audio feedback
│
├── requirements.txt                # Python dependencies
├── README.md                       # This file
├── start.sh                        # Linux/macOS startup script
└── start.bat                       # Windows startup script
```

### Data Flow

```
User Voice/Text → Command Parser → System Controller → OS Action
                     ↓
              AI Brain (fallback) → Voice Engine → Speech Output
                     ↓
              Socket.IO → Web UI Update
```

---

## API Documentation

### REST Endpoints

#### GET /api/status
Returns current system status.

**Response:**
```json
{
  "active": true,
  "listening": false,
  "processing": false,
  "voice_enabled": true,
  "system": "Windows",
  "version": "3.0.0"
}
```

#### GET /api/system-stats
Returns real-time system statistics.

**Response:**
```json
{
  "cpu_percent": 15.2,
  "memory": {
    "total": 16.0,
    "used": 7.2,
    "percent": 45.0
  },
  "disk": {
    "total": 512.0,
    "used": 307.2,
    "percent": 60.0
  },
  "network": {
    "sent": 145.6,
    "recv": 892.3
  },
  "battery": {
    "percent": 85,
    "plugged": true
  }
}
```

#### POST /api/command
Execute a text command.

**Request:**
```json
{
  "command": "Open Chrome"
}
```

**Response:**
```json
{
  "success": true,
  "response": "Opening Chrome..."
}
```

#### POST /api/voice/start
Start voice listening mode.

**Response:**
```json
{
  "status": "started"
}
```

#### POST /api/voice/stop
Stop voice listening mode.

**Response:**
```json
{
  "status": "stopped"
}
```

#### POST /api/voice/toggle
Toggle voice output (TTS).

**Response:**
```json
{
  "voice_enabled": false
}
```

#### GET /api/chat/history
Get chat message history.

**Response:**
```json
[
  {
    "type": "jarvis",
    "text": "Welcome back, sir...",
    "timestamp": "2026-06-20T12:00:00"
  }
]
```

#### POST /api/chat/clear
Clear chat history.

**Response:**
```json
{
  "success": true
}
```

### Socket.IO Events

#### Client → Server
- `text_command` — Send text command
  ```json
  { "command": "Open Chrome" }
  ```

#### Server → Client
- `connected` — Connection established
- `status_update` — System status changed
- `listening_state` — Voice state changed (listening/processing)
- `command_received` — Command acknowledged
- `chat_message` — New chat message
- `error` — Error occurred

---

## Configuration

### config/settings.py

```python
# Server settings
HOST = '0.0.0.0'          # Bind address
PORT = 5000               # Server port
DEBUG = False             # Debug mode

# Voice settings
VOICE_ENABLED = True      # Enable TTS
VOICE_RATE = 175          # Speech speed (words/min)
VOICE_VOLUME = 0.9        # Speech volume (0.0-1.0)
WAKE_WORD = 'jarvis'      # Activation phrase
CONFIDENCE_THRESHOLD = 0.7 # Minimum recognition confidence

# System settings
AUTO_OPEN_BROWSER = True  # Auto-open browser on start
SYSTEM_STATS_INTERVAL = 3 # Stats update interval (seconds)
MAX_CHAT_HISTORY = 100    # Max chat messages to keep

# Security
CONFIRM_DANGEROUS = True  # Confirm shutdown/delete commands
```

### Environment Variables

```bash
# Override settings via environment
export JARVIS_HOST=0.0.0.0
export JARVIS_PORT=8080
export JARVIS_DEBUG=False
export JARVIS_LOG_LEVEL=INFO
```

---

## Troubleshooting

### Common Issues

#### "No module named 'pyaudio'"
**Solution:**
```bash
# Windows
pip install pipwin
pipwin install pyaudio

# Linux
sudo apt-get install python3-pyaudio portaudio19-dev

# macOS
brew install portaudio
pip install pyaudio
```

#### "Microphone not detected"
**Solution:**
- Check microphone permissions in OS settings
- Test with: `python -m speech_recognition`
- Try different microphone index in code

#### "Voice not speaking"
**Solution:**
- **Windows**: Check "Text to Speech" settings in Control Panel
- **Linux**: Install espeak: `sudo apt-get install espeak`
- **macOS**: Check System Preferences > Accessibility > Speech

#### "Application not opening"
**Solution:**
- Check if application is installed
- Try full application name (e.g., "google-chrome" instead of "chrome")
- Some apps may need path adjustment in system_control.py

#### "Permission denied" on file operations
**Solution:**
- Run with appropriate permissions
- On Linux: `sudo python app.py` (use with caution)
- Check file/folder permissions

#### "Socket.IO connection failed"
**Solution:**
- Ensure server is running
- Check firewall settings (port 5000)
- Try accessing via `http://127.0.0.1:5000`

### Debug Mode

Enable debug logging:
```bash
export JARVIS_LOG_LEVEL=DEBUG
python app.py
```

### Getting Help

1. Check the logs in `logs/jarvis.log`
2. Run with debug mode enabled
3. Check browser console (F12) for client-side errors
4. Verify all dependencies are installed: `pip list`

---

## Safety & Security

### Dangerous Commands
The following commands require confirmation or have safety measures:

| Command | Safety Measure |
|---------|---------------|
| Shutdown | 60-second delay with cancel option |
| Restart | 60-second delay with cancel option |
| Sleep | Confirmation prompt |
| Delete file | Confirmation for non-empty folders |
| Kill process | Lists matching processes first |
| Empty trash | Confirmation prompt |
| Run shell command | Restricted to safe commands |

### Best Practices
1. **Run as regular user** — Avoid running as administrator/root
2. **Review commands** — Verify voice-recognized commands before execution
3. **Backup important data** — Before file operations
4. **Use in safe environment** — Test commands in non-critical situations first
5. **Monitor activity log** — Check the log for unexpected actions

### Privacy
- Voice data is processed locally (Google Speech API sends audio for recognition)
- No data is stored on external servers
- Chat history is kept in memory only (cleared on restart)
- System stats are computed locally

---

## Development

### Adding New Commands

1. Edit `modules/command_parser.py`:
```python
# Add regex pattern
r'pattern_here': {
    'cmd': 'command_name',
    'extract': 'parameter_name'
}
```

2. Edit `modules/system_control.py`:
```python
def _command_name(self, params):
    """Description of command"""
    # Implementation here
    return "Success message"
```

3. Add to `supported_commands` dictionary in `SystemController.__init__`.

### Customizing Voice

Edit `modules/voice_engine.py`:
```python
# Change speech rate (words per minute)
engine.setProperty('rate', 200)

# Change volume (0.0 to 1.0)
engine.setProperty('volume', 1.0)

# Change voice
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Try different indices
```

### Changing the UI Theme

Edit `templates/index.html` CSS variables:
```css
:root {
    --primary: #00d4ff;        /* Main accent color */
    --secondary: #ff6b35;      /* Secondary accent */
    --accent: #00ff88;         /* Success color */
    --danger: #ff3366;         /* Error color */
    --bg: #050810;             /* Background */
}
```

### Building from Source

```bash
# Clone repository (if using git)
git clone https://github.com/yourusername/jarvis.git
cd jarvis

# Install dev dependencies
pip install -r requirements.txt
pip install pytest black flake8

# Run tests
pytest

# Format code
black .

# Lint code
flake8
```

---

## Changelog

### v3.0.0 (2026-06-20)
- **Initial Production Release**
- 50+ system control commands
- Real-time voice recognition and TTS
- Futuristic HUD web interface
- Live system metrics monitoring
- WebSocket real-time communication
- Cross-platform support (Windows/Linux/macOS)
- Comprehensive safety features

### Planned Features
- [ ] Integration with OpenAI/Claude API for advanced AI
- [ ] Home automation control (IoT devices)
- [ ] Email and calendar integration
- [ ] Custom skill/plugin system
- [ ] Mobile companion app
- [ ] Docker containerization
- [ ] Multi-language support

---

## Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch: `git checkout -b feature-name`
3. Make your changes
4. Run tests: `pytest`
5. Commit: `git commit -m "Add feature"`
6. Push: `git push origin feature-name`
7. Submit a pull request

### Code Style
- Follow PEP 8
- Use type hints where possible
- Add docstrings to all functions
- Keep functions under 50 lines

---

## License

```
MIT License

Copyright (c) 2026 JARVIS Project

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT.
```

---

## Acknowledgments

- **Flask** — Web framework
- **Socket.IO** — Real-time communication
- **SpeechRecognition** — Voice recognition
- **pyttsx3** — Text-to-speech
- **psutil** — System monitoring
- **pyautogui** — GUI automation

---

<p align="center">
  <b>Built with Python, Flask, and the spirit of innovation.</b>
</p>

<p align="center">
  <i>"Sometimes you gotta run before you can walk." — Tony Stark</i>
</p>
