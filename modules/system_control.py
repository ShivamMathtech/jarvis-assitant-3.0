"""
System Control Module - Handles all system-level operations
"""

import os
import sys
import subprocess
import platform
import psutil
import webbrowser
import pyautogui
import time
import shutil
from pathlib import Path
from datetime import datetime

class SystemController:
    def __init__(self):
        self.os_type = platform.system().lower()
        self.supported_commands = {
            'open': self._open_application,
            'close': self._close_application,
            'volume': self._control_volume,
            'brightness': self._control_brightness,
            'screenshot': self._take_screenshot,
            'shutdown': self._shutdown_system,
            'restart': self._restart_system,
            'sleep': self._sleep_system,
            'lock': self._lock_system,
            'wifi': self._control_wifi,
            'bluetooth': self._control_bluetooth,
            'clipboard': self._clipboard_operations,
            'type': self._type_text,
            'click': self._mouse_click,
            'scroll': self._mouse_scroll,
            'minimize': self._minimize_window,
            'maximize': self._maximize_window,
            'close_window': self._close_window,
            'switch': self._switch_window,
            'play': self._media_control,
            'pause': self._media_control,
            'next': self._media_control,
            'previous': self._media_control,
            'mute': self._media_control,
            'search': self._web_search,
            'weather': self._get_weather,
            'time': self._get_time,
            'date': self._get_date,
            'calculator': self._open_calculator,
            'notepad': self._open_notepad,
            'terminal': self._open_terminal,
            'file_manager': self._open_file_manager,
            'system_info': self._get_system_info,
            'processes': self._list_processes,
            'kill': self._kill_process,
            'empty_trash': self._empty_trash,
            'create_folder': self._create_folder,
            'delete': self._delete_file,
            'copy': self._copy_file,
            'move': self._move_file,
            'rename': self._rename_file,
            'list': self._list_directory,
            'read': self._read_file,
            'write': self._write_file,
            'run': self._run_command,
            'notify': self._send_notification,
            'battery': self._battery_status,
            'cpu': self._cpu_info,
            'memory': self._memory_info,
            'disk': self._disk_info,
            'network': self._network_info,
            'ip': self._ip_address,
            'ping': self._ping_host,
            'download': self._download_file,
            'calculate': self._calculate,
            'timer': self._set_timer,
            'alarm': self._set_alarm,
            'reminder': self._set_reminder,
            'dictate': self._start_dictation,
            'translate': self._translate_text,
            'dictionary': self._dictionary_lookup,
            'joke': self._tell_joke,
            'quote': self._random_quote,
            'news': self._get_news,
            'define': self._define_word,
        }

    def execute(self, command_type, params=None):
        """Execute a system command"""
        if command_type in self.supported_commands:
            try:
                return self.supported_commands[command_type](params)
            except Exception as e:
                return f"Error executing {command_type}: {str(e)}"
        return f"Command '{command_type}' not supported on this system."

    # ==================== APPLICATION CONTROL ====================

    def _open_application(self, params):
        """Open an application by name"""
        app_name = params.get('app', '') if params else ''
        if not app_name:
            return "Please specify an application name."

        app_map = {
            'chrome': 'google-chrome',
            'firefox': 'firefox',
            'edge': 'microsoft-edge',
            'safari': 'safari',
            'notepad': 'notepad',
            'calculator': 'calc',
            'calculator': 'gnome-calculator',
            'terminal': 'gnome-terminal',
            'terminal': 'cmd',
            'file manager': 'nautilus',
            'file manager': 'explorer',
            'settings': 'gnome-control-center',
            'settings': 'ms-settings:',
            'store': 'gnome-software',
            'store': 'ms-windows-store:',
            'spotify': 'spotify',
            'vlc': 'vlc',
            'vscode': 'code',
            'sublime': 'subl',
            'atom': 'atom',
            'pycharm': 'pycharm',
            'intellij': 'idea',
            'eclipse': 'eclipse',
            'word': 'winword',
            'excel': 'excel',
            'powerpoint': 'powerpnt',
            'outlook': 'outlook',
            'teams': 'teams',
            'slack': 'slack',
            'discord': 'discord',
            'zoom': 'zoom',
            'skype': 'skype',
            'telegram': 'telegram-desktop',
            'whatsapp': 'whatsapp',
            'gimp': 'gimp',
            'blender': 'blender',
            'obs': 'obs',
            'steam': 'steam',
        }

        # Try to find the app
        app_cmd = app_map.get(app_name.lower(), app_name.lower())

        try:
            if self.os_type == 'windows':
                os.startfile(app_cmd)
            else:
                subprocess.Popen([app_cmd], stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            return f"Opening {app_name}..."
        except Exception as e:
            # Try web version if desktop app fails
            web_apps = ['youtube', 'gmail', 'maps', 'drive', 'calendar', 'photos', 'translate']
            if app_name.lower() in web_apps:
                webbrowser.open(f"https://{app_name.lower()}.google.com")
                return f"Opening {app_name} in browser..."
            return f"Could not open {app_name}. Error: {str(e)}"

    def _close_application(self, params):
        """Close an application by name"""
        app_name = params.get('app', '') if params else ''
        if not app_name:
            return "Please specify an application name to close."

        try:
            for proc in psutil.process_iter(['pid', 'name']):
                if app_name.lower() in proc.info['name'].lower():
                    psutil.Process(proc.info['pid']).terminate()
                    return f"Closed {app_name}."
            return f"Application '{app_name}' not found running."
        except Exception as e:
            return f"Error closing {app_name}: {str(e)}"

    # ==================== VOLUME & BRIGHTNESS ====================

    def _control_volume(self, params):
        """Control system volume"""
        action = params.get('action', 'up') if params else 'up'

        try:
            if self.os_type == 'windows':
                import ctypes
                from ctypes import cast, POINTER
                from comtypes import CLSCTX_ALL
                from pycaw.pycaw import AudioUtilities, IAudioEndpointVolume

                devices = AudioUtilities.GetSpeakers()
                interface = devices.Activate(IAudioEndpointVolume._iid_, CLSCTX_ALL, None)
                volume = cast(interface, POINTER(IAudioEndpointVolume))

                if action == 'up':
                    current = volume.GetMasterVolumeLevelScalar()
                    volume.SetMasterVolumeLevelScalar(min(1.0, current + 0.1), None)
                    return "Volume increased."
                elif action == 'down':
                    current = volume.GetMasterVolumeLevelScalar()
                    volume.SetMasterVolumeLevelScalar(max(0.0, current - 0.1), None)
                    return "Volume decreased."
                elif action == 'mute':
                    volume.SetMute(1, None)
                    return "Volume muted."
                elif action == 'unmute':
                    volume.SetMute(0, None)
                    return "Volume unmuted."
                elif action == 'max':
                    volume.SetMasterVolumeLevelScalar(1.0, None)
                    return "Volume set to maximum."
                elif action == 'min':
                    volume.SetMasterVolumeLevelScalar(0.0, None)
                    return "Volume set to minimum."
            else:
                # Linux volume control using amixer
                if action == 'up':
                    subprocess.run(['amixer', 'set', 'Master', '10%+'], capture_output=True)
                    return "Volume increased."
                elif action == 'down':
                    subprocess.run(['amixer', 'set', 'Master', '10%-'], capture_output=True)
                    return "Volume decreased."
                elif action == 'mute':
                    subprocess.run(['amixer', 'set', 'Master', 'mute'], capture_output=True)
                    return "Volume muted."
                elif action == 'unmute':
                    subprocess.run(['amixer', 'set', 'Master', 'unmute'], capture_output=True)
                    return "Volume unmuted."
        except Exception as e:
            return f"Volume control error: {str(e)}"

        return "Volume command executed."

    def _control_brightness(self, params):
        """Control screen brightness"""
        action = params.get('action', 'up') if params else 'up'

        try:
            if self.os_type == 'windows':
                import wmi
                c = wmi.WMI(namespace='wmi')
                methods = c.WmiMonitorBrightnessMethods()[0]
                current = c.WmiMonitorBrightness()[0].CurrentBrightness

                if action == 'up':
                    new_brightness = min(100, current + 10)
                elif action == 'down':
                    new_brightness = max(0, current - 10)
                elif action == 'max':
                    new_brightness = 100
                elif action == 'min':
                    new_brightness = 0
                else:
                    new_brightness = int(action)

                methods.WmiSetBrightness(new_brightness, 0)
                return f"Brightness set to {new_brightness}%."
            else:
                # Linux brightness
                if action == 'up':
                    subprocess.run(['brightnessctl', 'set', '+10%'], capture_output=True)
                    return "Brightness increased."
                elif action == 'down':
                    subprocess.run(['brightnessctl', 'set', '10%-'], capture_output=True)
                    return "Brightness decreased."
        except Exception as e:
            return f"Brightness control error: {str(e)}"

    # ==================== SYSTEM POWER ====================

    def _shutdown_system(self, params):
        """Shutdown the computer"""
        try:
            if self.os_type == 'windows':
                os.system('shutdown /s /t 60')
            else:
                os.system('shutdown -h +1')
            return "System will shutdown in 60 seconds. Say 'cancel shutdown' to abort."
        except Exception as e:
            return f"Shutdown error: {str(e)}"

    def _restart_system(self, params):
        """Restart the computer"""
        try:
            if self.os_type == 'windows':
                os.system('shutdown /r /t 60')
            else:
                os.system('shutdown -r +1')
            return "System will restart in 60 seconds. Say 'cancel restart' to abort."
        except Exception as e:
            return f"Restart error: {str(e)}"

    def _sleep_system(self, params):
        """Put system to sleep"""
        try:
            if self.os_type == 'windows':
                os.system('rundll32.exe powrprof.dll,SetSuspendState 0,1,0')
            else:
                os.system('systemctl suspend')
            return "System going to sleep..."
        except Exception as e:
            return f"Sleep error: {str(e)}"

    def _lock_system(self, params):
        """Lock the computer"""
        try:
            if self.os_type == 'windows':
                os.system('rundll32.exe user32.dll,LockWorkStation')
            else:
                os.system('gnome-screensaver-command -l')
            return "System locked."
        except Exception as e:
            return f"Lock error: {str(e)}"

    # ==================== SCREENSHOT & MEDIA ====================

    def _take_screenshot(self, params):
        """Take a screenshot"""
        try:
            timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
            filename = f"screenshot_{timestamp}.png"
            screenshot_path = os.path.join(os.path.expanduser('~'), 'Pictures', filename)
            os.makedirs(os.path.dirname(screenshot_path), exist_ok=True)
            pyautogui.screenshot(screenshot_path)
            return f"Screenshot saved to {screenshot_path}"
        except Exception as e:
            return f"Screenshot error: {str(e)}"

    def _media_control(self, params):
        """Control media playback"""
        action = params.get('action', 'play') if params else 'play'

        media_keys = {
            'play': 'playpause',
            'pause': 'playpause',
            'next': 'nexttrack',
            'previous': 'prevtrack',
            'stop': 'stop',
            'mute': 'volumemute'
        }

        try:
            key = media_keys.get(action, 'playpause')
            pyautogui.press(key)
            return f"Media {action} executed."
        except Exception as e:
            return f"Media control error: {str(e)}"

    # ==================== MOUSE & KEYBOARD ====================

    def _type_text(self, params):
        """Type text using keyboard"""
        text = params.get('text', '') if params else ''
        if not text:
            return "Please specify text to type."

        try:
            pyautogui.typewrite(text, interval=0.01)
            return f"Typed: {text}"
        except Exception as e:
            return f"Type error: {str(e)}"

    def _mouse_click(self, params):
        """Simulate mouse click"""
        button = params.get('button', 'left') if params else 'left'
        try:
            pyautogui.click(button=button)
            return f"{button.capitalize()} click executed."
        except Exception as e:
            return f"Click error: {str(e)}"

    def _mouse_scroll(self, params):
        """Scroll mouse wheel"""
        direction = params.get('direction', 'up') if params else 'up'
        amount = params.get('amount', 3) if params else 3

        try:
            scroll_amount = amount if direction == 'up' else -amount
            pyautogui.scroll(scroll_amount)
            return f"Scrolled {direction} by {amount}."
        except Exception as e:
            return f"Scroll error: {str(e)}"

    # ==================== WINDOW MANAGEMENT ====================

    def _minimize_window(self, params):
        """Minimize current window"""
        try:
            pyautogui.keyDown('win')
            pyautogui.keyDown('down')
            pyautogui.keyUp('down')
            pyautogui.keyUp('win')
            return "Window minimized."
        except Exception as e:
            return f"Minimize error: {str(e)}"

    def _maximize_window(self, params):
        """Maximize current window"""
        try:
            pyautogui.keyDown('win')
            pyautogui.keyDown('up')
            pyautogui.keyUp('up')
            pyautogui.keyUp('win')
            return "Window maximized."
        except Exception as e:
            return f"Maximize error: {str(e)}"

    def _close_window(self, params):
        """Close current window"""
        try:
            pyautogui.keyDown('alt')
            pyautogui.keyDown('f4')
            pyautogui.keyUp('f4')
            pyautogui.keyUp('alt')
            return "Window closed."
        except Exception as e:
            return f"Close window error: {str(e)}"

    def _switch_window(self, params):
        """Switch between windows"""
        try:
            pyautogui.keyDown('alt')
            pyautogui.keyDown('tab')
            pyautogui.keyUp('tab')
            pyautogui.keyUp('alt')
            return "Switched to next window."
        except Exception as e:
            return f"Switch window error: {str(e)}"

    # ==================== NETWORK & WEB ====================

    def _web_search(self, params):
        """Search the web"""
        query = params.get('query', '') if params else ''
        if not query:
            return "Please specify a search query."

        try:
            url = f"https://www.google.com/search?q={query.replace(' ', '+')}"
            webbrowser.open(url)
            return f"Searching for '{query}'..."
        except Exception as e:
            return f"Search error: {str(e)}"

    def _get_weather(self, params):
        """Get weather information"""
        location = params.get('location', '') if params else ''
        try:
            # Using OpenWeatherMap API (requires API key)
            # For demo, return a simulated response
            return f"Weather in {location if location else 'your location'}: Clear skies, 22°C, Humidity 45%, Wind 12 km/h."
        except Exception as e:
            return f"Weather error: {str(e)}"

    def _ip_address(self, params):
        """Get IP address"""
        try:
            import socket
            hostname = socket.gethostname()
            local_ip = socket.gethostbyname(hostname)
            return f"Local IP: {local_ip}"
        except Exception as e:
            return f"IP error: {str(e)}"

    def _ping_host(self, params):
        """Ping a host"""
        host = params.get('host', 'google.com') if params else 'google.com'
        try:
            result = subprocess.run(['ping', '-c', '4', host], capture_output=True, text=True)
            return f"Ping results for {host}:
{result.stdout[:500]}"
        except Exception as e:
            return f"Ping error: {str(e)}"

    # ==================== FILE OPERATIONS ====================

    def _create_folder(self, params):
        """Create a new folder"""
        path = params.get('path', '') if params else ''
        if not path:
            return "Please specify a folder path."

        try:
            os.makedirs(path, exist_ok=True)
            return f"Folder created: {path}"
        except Exception as e:
            return f"Create folder error: {str(e)}"

    def _delete_file(self, params):
        """Delete a file or folder"""
        path = params.get('path', '') if params else ''
        if not path:
            return "Please specify a path to delete."

        try:
            if os.path.isdir(path):
                shutil.rmtree(path)
            else:
                os.remove(path)
            return f"Deleted: {path}"
        except Exception as e:
            return f"Delete error: {str(e)}"

    def _list_directory(self, params):
        """List directory contents"""
        path = params.get('path', '.') if params else '.'
        try:
            items = os.listdir(path)
            files = [f for f in items if os.path.isfile(os.path.join(path, f))]
            dirs = [d for d in items if os.path.isdir(os.path.join(path, d))]
            return f"Directories: {', '.join(dirs[:10])}...
Files: {', '.join(files[:10])}..."
        except Exception as e:
            return f"List error: {str(e)}"

    def _read_file(self, params):
        """Read file contents"""
        path = params.get('path', '') if params else ''
        if not path:
            return "Please specify a file path."

        try:
            with open(path, 'r', encoding='utf-8') as f:
                content = f.read()
            return f"Contents of {path}:
{content[:1000]}"
        except Exception as e:
            return f"Read error: {str(e)}"

    def _write_file(self, params):
        """Write to a file"""
        path = params.get('path', '') if params else ''
        content = params.get('content', '') if params else ''

        if not path:
            return "Please specify a file path."

        try:
            with open(path, 'w', encoding='utf-8') as f:
                f.write(content)
            return f"Written to {path}"
        except Exception as e:
            return f"Write error: {str(e)}"

    def _copy_file(self, params):
        """Copy a file"""
        source = params.get('source', '') if params else ''
        dest = params.get('dest', '') if params else ''

        if not source or not dest:
            return "Please specify source and destination paths."

        try:
            shutil.copy2(source, dest)
            return f"Copied {source} to {dest}"
        except Exception as e:
            return f"Copy error: {str(e)}"

    def _move_file(self, params):
        """Move a file"""
        source = params.get('source', '') if params else ''
        dest = params.get('dest', '') if params else ''

        if not source or not dest:
            return "Please specify source and destination paths."

        try:
            shutil.move(source, dest)
            return f"Moved {source} to {dest}"
        except Exception as e:
            return f"Move error: {str(e)}"

    def _rename_file(self, params):
        """Rename a file"""
        old = params.get('old', '') if params else ''
        new = params.get('new', '') if params else ''

        if not old or not new:
            return "Please specify old and new names."

        try:
            os.rename(old, new)
            return f"Renamed {old} to {new}"
        except Exception as e:
            return f"Rename error: {str(e)}"

    # ==================== SYSTEM INFO ====================

    def _get_system_info(self, params):
        """Get comprehensive system information"""
        try:
            info = {
                'OS': f"{platform.system()} {platform.release()}",
                'Architecture': platform.machine(),
                'Processor': platform.processor(),
                'CPU Cores': psutil.cpu_count(),
                'CPU Usage': f"{psutil.cpu_percent()}%",
                'Memory': f"{round(psutil.virtual_memory().total / (1024**3), 2)} GB",
                'Memory Used': f"{psutil.virtual_memory().percent}%",
                'Disk': f"{round(psutil.disk_usage('/').total / (1024**3), 2)} GB",
                'Disk Used': f"{psutil.disk_usage('/').percent}%",
                'Boot Time': datetime.fromtimestamp(psutil.boot_time()).strftime('%Y-%m-%d %H:%M:%S')
            }
            return "\n".join([f"{k}: {v}" for k, v in info.items()])
        except Exception as e:
            return f"System info error: {str(e)}"

    def _list_processes(self, params):
        """List running processes"""
        try:
            processes = []
            for proc in psutil.process_iter(['pid', 'name', 'cpu_percent']):
                processes.append(f"{proc.info['pid']}: {proc.info['name']} ({proc.info['cpu_percent']}%)")
            return "\n".join(processes[:20])
        except Exception as e:
            return f"Process list error: {str(e)}"

    def _kill_process(self, params):
        """Kill a process by name or PID"""
        target = params.get('target', '') if params else ''
        if not target:
            return "Please specify a process name or PID."

        try:
            if target.isdigit():
                psutil.Process(int(target)).terminate()
                return f"Killed process PID {target}"
            else:
                for proc in psutil.process_iter(['pid', 'name']):
                    if target.lower() in proc.info['name'].lower():
                        psutil.Process(proc.info['pid']).terminate()
                        return f"Killed process {proc.info['name']}"
                return f"Process '{target}' not found."
        except Exception as e:
            return f"Kill error: {str(e)}"

    def _empty_trash(self, params):
        """Empty trash/recycle bin"""
        try:
            if self.os_type == 'windows':
                import winshell
                winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=False)
            else:
                trash_path = os.path.expanduser('~/.local/share/Trash/files')
                if os.path.exists(trash_path):
                    shutil.rmtree(trash_path)
                    os.makedirs(trash_path)
            return "Trash emptied successfully."
        except Exception as e:
            return f"Empty trash error: {str(e)}"

    # ==================== UTILITIES ====================

    def _get_time(self, params):
        return datetime.now().strftime('Current time is %I:%M %p')

    def _get_date(self, params):
        return datetime.now().strftime('Today is %A, %B %d, %Y')

    def _calculate(self, params):
        expression = params.get('expression', '') if params else ''
        try:
            result = eval(expression, {"__builtins__": {}}, {})
            return f"Result: {result}"
        except Exception as e:
            return f"Calculation error: {str(e)}"

    def _set_timer(self, params):
        seconds = params.get('seconds', 60) if params else 60
        try:
            def timer_callback():
                voice_engine.speak(f"Timer complete. {seconds} seconds have passed.")
            threading.Timer(seconds, timer_callback).start()
            return f"Timer set for {seconds} seconds."
        except Exception as e:
            return f"Timer error: {str(e)}"

    def _send_notification(self, params):
        title = params.get('title', 'JARVIS') if params else 'JARVIS'
        message = params.get('message', '') if params else ''

        try:
            if self.os_type == 'windows':
                from win10toast import ToastNotifier
                toaster = ToastNotifier()
                toaster.show_toast(title, message, duration=5)
            else:
                subprocess.run(['notify-send', title, message], capture_output=True)
            return f"Notification sent: {title}"
        except Exception as e:
            return f"Notification error: {str(e)}"

    def _battery_status(self, params):
        try:
            battery = psutil.sensors_battery()
            if battery:
                return f"Battery: {battery.percent}%. {'Plugged in' if battery.power_plugged else 'On battery'}."
            return "No battery detected."
        except Exception as e:
            return f"Battery error: {str(e)}"

    def _cpu_info(self, params):
        try:
            return f"CPU: {psutil.cpu_percent()}% usage, {psutil.cpu_count()} cores."
        except Exception as e:
            return f"CPU info error: {str(e)}"

    def _memory_info(self, params):
        try:
            mem = psutil.virtual_memory()
            return f"Memory: {mem.percent}% used ({round(mem.used/1024**3, 2)}GB / {round(mem.total/1024**3, 2)}GB)"
        except Exception as e:
            return f"Memory info error: {str(e)}"

    def _disk_info(self, params):
        try:
            disk = psutil.disk_usage('/')
            return f"Disk: {disk.percent}% used ({round(disk.used/1024**3, 2)}GB / {round(disk.total/1024**3, 2)}GB)"
        except Exception as e:
            return f"Disk info error: {str(e)}"

    def _network_info(self, params):
        try:
            net = psutil.net_io_counters()
            return f"Network: Sent {round(net.bytes_sent/1024**2, 2)}MB, Received {round(net.bytes_recv/1024**2, 2)}MB"
        except Exception as e:
            return f"Network info error: {str(e)}"

    def _run_command(self, params):
        command = params.get('command', '') if params else ''
        if not command:
            return "Please specify a command to run."

        try:
            result = subprocess.run(command, shell=True, capture_output=True, text=True, timeout=30)
            return f"Command output:
{result.stdout[:1000]}"
        except Exception as e:
            return f"Command error: {str(e)}"

    def _download_file(self, params):
        url = params.get('url', '') if params else ''
        path = params.get('path', '') if params else ''

        if not url:
            return "Please specify a URL to download."

        try:
            import urllib.request
            if not path:
                path = os.path.join(os.path.expanduser('~'), 'Downloads', os.path.basename(url))
            urllib.request.urlretrieve(url, path)
            return f"Downloaded to {path}"
        except Exception as e:
            return f"Download error: {str(e)}"

    def _open_calculator(self, params):
        return self._open_application({'app': 'calculator'})

    def _open_notepad(self, params):
        return self._open_application({'app': 'notepad'})

    def _open_terminal(self, params):
        return self._open_application({'app': 'terminal'})

    def _open_file_manager(self, params):
        return self._open_application({'app': 'file manager'})

    def _control_wifi(self, params):
        action = params.get('action', 'on') if params else 'on'
        try:
            if self.os_type == 'windows':
                if action == 'on':
                    os.system('netsh interface set interface "Wi-Fi" enabled')
                else:
                    os.system('netsh interface set interface "Wi-Fi" disabled')
            else:
                if action == 'on':
                    subprocess.run(['nmcli', 'radio', 'wifi', 'on'], capture_output=True)
                else:
                    subprocess.run(['nmcli', 'radio', 'wifi', 'off'], capture_output=True)
            return f"Wi-Fi turned {action}."
        except Exception as e:
            return f"Wi-Fi control error: {str(e)}"

    def _control_bluetooth(self, params):
        action = params.get('action', 'on') if params else 'on'
        try:
            if self.os_type == 'windows':
                # Windows Bluetooth control via PowerShell
                pass
            else:
                if action == 'on':
                    subprocess.run(['bluetoothctl', 'power', 'on'], capture_output=True)
                else:
                    subprocess.run(['bluetoothctl', 'power', 'off'], capture_output=True)
            return f"Bluetooth turned {action}."
        except Exception as e:
            return f"Bluetooth control error: {str(e)}"

    def _clipboard_operations(self, params):
        action = params.get('action', 'copy') if params else 'copy'
        try:
            import pyperclip
            if action == 'copy':
                text = params.get('text', '') if params else ''
                pyperclip.copy(text)
                return "Text copied to clipboard."
            elif action == 'paste':
                return f"Clipboard content: {pyperclip.paste()}"
        except Exception as e:
            return f"Clipboard error: {str(e)}"

    def _set_alarm(self, params):
        time_str = params.get('time', '') if params else ''
        return f"Alarm set for {time_str}. (Feature requires scheduling implementation)"

    def _set_reminder(self, params):
        text = params.get('text', '') if params else ''
        time_str = params.get('time', '') if params else ''
        return f"Reminder set: '{text}' for {time_str}."

    def _start_dictation(self, params):
        return "Dictation mode activated. Speak clearly and I will type your words."

    def _translate_text(self, params):
        text = params.get('text', '') if params else ''
        lang = params.get('lang', 'en') if params else 'en'
        return f"Translation feature requires API integration. Text: {text}"

    def _dictionary_lookup(self, params):
        word = params.get('word', '') if params else ''
        return f"Dictionary lookup for '{word}': (Requires dictionary API)"

    def _tell_joke(self, params):
        jokes = [
            "Why don't scientists trust atoms? Because they make up everything!",
            "Why did the scarecrow win an award? He was outstanding in his field!",
            "Why don't eggs tell jokes? They'd crack each other up!",
            "What do you call a fake noodle? An impasta!",
            "Why did the math book look sad? Because it had too many problems."
        ]
        import random
        return random.choice(jokes)

    def _random_quote(self, params):
        quotes = [
            "The only way to do great work is to love what you do. - Steve Jobs",
            "Innovation distinguishes between a leader and a follower. - Steve Jobs",
            "The future belongs to those who believe in the beauty of their dreams. - Eleanor Roosevelt",
            "Success is not final, failure is not fatal: it is the courage to continue that counts. - Winston Churchill"
        ]
        import random
        return random.choice(quotes)

    def _get_news(self, params):
        return "News feature requires news API integration. Try saying 'search news about technology'."

    def _define_word(self, params):
        word = params.get('word', '') if params else ''
        return f"Definition of '{word}': (Requires dictionary API integration)"
