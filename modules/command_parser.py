"""
Command Parser Module - Parses natural language into system commands
"""

import re
import json

class CommandParser:
    def __init__(self):
        self.command_patterns = {
            # Application control
            r'open\s+(?:the\s+)?(.+)': {'cmd': 'open', 'extract': 'app'},
            r'launch\s+(?:the\s+)?(.+)': {'cmd': 'open', 'extract': 'app'},
            r'start\s+(?:the\s+)?(.+)': {'cmd': 'open', 'extract': 'app'},
            r'close\s+(?:the\s+)?(.+)': {'cmd': 'close', 'extract': 'app'},
            r'kill\s+(?:the\s+)?(.+)': {'cmd': 'close', 'extract': 'app'},
            r'quit\s+(?:the\s+)?(.+)': {'cmd': 'close', 'extract': 'app'},

            # Volume
            r'(?:turn\s+)?(?:the\s+)?volume\s+(up|down)': {'cmd': 'volume', 'action': 'match'},
            r'(?:turn\s+)?(?:the\s+)?volume\s+(on|off)': {'cmd': 'volume', 'action': 'match'},
            r'mute\s+(?:the\s+)?(?:volume|sound|audio)?': {'cmd': 'volume', 'action': 'mute'},
            r'unmute\s+(?:the\s+)?(?:volume|sound|audio)?': {'cmd': 'volume', 'action': 'unmute'},
            r'max\s+(?:the\s+)?volume': {'cmd': 'volume', 'action': 'max'},
            r'min\s+(?:the\s+)?volume': {'cmd': 'volume', 'action': 'min'},
            r'volume\s+(?:to\s+)?(\d+)': {'cmd': 'volume', 'action': 'set'},

            # Brightness
            r'(?:turn\s+)?(?:the\s+)?brightness\s+(up|down)': {'cmd': 'brightness', 'action': 'match'},
            r'(?:turn\s+)?(?:the\s+)?brightness\s+(?:to\s+)?(\d+)': {'cmd': 'brightness', 'action': 'set'},
            r'max\s+(?:the\s+)?brightness': {'cmd': 'brightness', 'action': 'max'},
            r'min\s+(?:the\s+)?brightness': {'cmd': 'brightness', 'action': 'min'},

            # System power
            r'shut\s*down\s+(?:the\s+)?(?:computer|pc|system|machine)?': {'cmd': 'shutdown'},
            r'turn\s+off\s+(?:the\s+)?(?:computer|pc|system|machine)?': {'cmd': 'shutdown'},
            r'restart\s+(?:the\s+)?(?:computer|pc|system|machine)?': {'cmd': 'restart'},
            r'reboot\s+(?:the\s+)?(?:computer|pc|system|machine)?': {'cmd': 'restart'},
            r'sleep\s+(?:the\s+)?(?:computer|pc|system|machine)?': {'cmd': 'sleep'},
            r'put\s+(?:the\s+)?(?:computer|pc|system|machine)?\s+to\s+sleep': {'cmd': 'sleep'},
            r'lock\s+(?:the\s+)?(?:computer|pc|system|machine|screen)?': {'cmd': 'lock'},
            r'cancel\s+(?:the\s+)?(?:shutdown|restart)': {'cmd': 'run', 'command': 'shutdown /a' if __import__('sys').platform == 'win32' else 'shutdown -c'},

            # Screenshot
            r'take\s+(?:a\s+)?screenshot': {'cmd': 'screenshot'},
            r'capture\s+(?:the\s+)?screen': {'cmd': 'screenshot'},
            r'screen\s+grab': {'cmd': 'screenshot'},

            # Media control
            r'play\s+(?:the\s+)?(?:music|song|track|video|media)?': {'cmd': 'play', 'action': 'play'},
            r'pause\s+(?:the\s+)?(?:music|song|track|video|media)?': {'cmd': 'pause', 'action': 'pause'},
            r'resume\s+(?:the\s+)?(?:music|song|track|video|media)?': {'cmd': 'play', 'action': 'play'},
            r'stop\s+(?:the\s+)?(?:music|song|track|video|media)?': {'cmd': 'play', 'action': 'stop'},
            r'next\s+(?:track|song|video)': {'cmd': 'next', 'action': 'next'},
            r'previous\s+(?:track|song|video)': {'cmd': 'previous', 'action': 'previous'},
            r'skip\s+(?:track|song|video)': {'cmd': 'next', 'action': 'next'},
            r'mute\s+(?:the\s+)?(?:music|audio|media)?': {'cmd': 'mute', 'action': 'mute'},

            # Mouse & Keyboard
            r'type\s+(.+)': {'cmd': 'type', 'extract': 'text'},
            r'write\s+(.+)': {'cmd': 'type', 'extract': 'text'},
            r'enter\s+(.+)': {'cmd': 'type', 'extract': 'text'},
            r'click\s+(?:the\s+)?(?:left|right|middle)?\s*(?:button|mouse)?': {'cmd': 'click', 'extract': 'button'},
            r'right\s+click': {'cmd': 'click', 'action': 'right'},
            r'left\s+click': {'cmd': 'click', 'action': 'left'},
            r'double\s+click': {'cmd': 'click', 'action': 'left'},
            r'scroll\s+(up|down)': {'cmd': 'scroll', 'action': 'match'},
            r'scroll\s+(up|down)\s+(\d+)\s+(?:times|lines)?': {'cmd': 'scroll', 'action': 'match', 'amount': 'match2'},

            # Window management
            r'minimize\s+(?:the\s+)?(?:window|current\s+window)?': {'cmd': 'minimize'},
            r'maximize\s+(?:the\s+)?(?:window|current\s+window)?': {'cmd': 'maximize'},
            r'close\s+(?:the\s+)?(?:window|current\s+window)?': {'cmd': 'close_window'},
            r'switch\s+(?:to\s+)?(?:the\s+)?(?:next\s+)?window': {'cmd': 'switch'},
            r'alt\s+tab': {'cmd': 'switch'},

            # Web & Search
            r'search\s+(?:for\s+)?(.+)': {'cmd': 'search', 'extract': 'query'},
            r'google\s+(?:for\s+)?(.+)': {'cmd': 'search', 'extract': 'query'},
            r'look\s+up\s+(.+)': {'cmd': 'search', 'extract': 'query'},
            r'find\s+(?:information\s+)?(?:about\s+)?(.+)': {'cmd': 'search', 'extract': 'query'},
            r'weather\s+(?:in\s+)?(.+)?': {'cmd': 'weather', 'extract': 'location'},
            r'what\'s\s+(?:the\s+)?weather': {'cmd': 'weather'},

            # System info
            r'what\s+(?:is\s+)?(?:the\s+)?time': {'cmd': 'time'},
            r'what\s+time\s+is\s+it': {'cmd': 'time'},
            r'what\s+(?:is\s+)?(?:the\s+)?date': {'cmd': 'date'},
            r'what\s+day\s+is\s+it': {'cmd': 'date'},
            r'system\s+(?:info|information|status)': {'cmd': 'system_info'},
            r'computer\s+(?:info|information|status)': {'cmd': 'system_info'},
            r'show\s+(?:me\s+)?(?:the\s+)?processes': {'cmd': 'processes'},
            r'list\s+(?:the\s+)?processes': {'cmd': 'processes'},
            r'running\s+processes': {'cmd': 'processes'},
            r'kill\s+process\s+(.+)': {'cmd': 'kill', 'extract': 'target'},
            r'end\s+task\s+(.+)': {'cmd': 'kill', 'extract': 'target'},
            r'battery\s+(?:status|level|info)?': {'cmd': 'battery'},
            r'cpu\s+(?:usage|info|status)?': {'cmd': 'cpu'},
            r'memory\s+(?:usage|info|status)?': {'cmd': 'memory'},
            r'disk\s+(?:usage|info|status|space)?': {'cmd': 'disk'},
            r'network\s+(?:usage|info|status)?': {'cmd': 'network'},
            r'ip\s+(?:address)?': {'cmd': 'ip'},
            r'what\s+(?:is\s+)?my\s+ip': {'cmd': 'ip'},
            r'ping\s+(.+)': {'cmd': 'ping', 'extract': 'host'},

            # File operations
            r'create\s+(?:a\s+)?(?:new\s+)?folder\s+(?:called\s+)?(?:named\s+)?(.+)': {'cmd': 'create_folder', 'extract': 'path'},
            r'make\s+(?:a\s+)?(?:new\s+)?folder\s+(?:called\s+)?(?:named\s+)?(.+)': {'cmd': 'create_folder', 'extract': 'path'},
            r'delete\s+(?:the\s+)?(?:file\s+)?(.+)': {'cmd': 'delete', 'extract': 'path'},
            r'remove\s+(?:the\s+)?(?:file\s+)?(.+)': {'cmd': 'delete', 'extract': 'path'},
            r'copy\s+(?:the\s+)?(?:file\s+)?(.+)\s+to\s+(.+)': {'cmd': 'copy', 'extract': 'source', 'extract2': 'dest'},
            r'move\s+(?:the\s+)?(?:file\s+)?(.+)\s+to\s+(.+)': {'cmd': 'move', 'extract': 'source', 'extract2': 'dest'},
            r'rename\s+(?:the\s+)?(?:file\s+)?(.+)\s+to\s+(.+)': {'cmd': 'rename', 'extract': 'old', 'extract2': 'new'},
            r'list\s+(?:the\s+)?(?:files\s+in\s+)?(.+)': {'cmd': 'list', 'extract': 'path'},
            r'what\s+(?:is\s+)?(?:in\s+)?(.+)': {'cmd': 'list', 'extract': 'path'},
            r'read\s+(?:the\s+)?(?:file\s+)?(.+)': {'cmd': 'read', 'extract': 'path'},
            r'write\s+(.+)\s+to\s+(?:the\s+)?(?:file\s+)?(.+)': {'cmd': 'write', 'extract': 'content', 'extract2': 'path'},
            r'empty\s+(?:the\s+)?trash': {'cmd': 'empty_trash'},
            r'clear\s+(?:the\s+)?trash': {'cmd': 'empty_trash'},
            r'empty\s+(?:the\s+)?recycle\s+bin': {'cmd': 'empty_trash'},

            # Utilities
            r'calculate\s+(.+)': {'cmd': 'calculate', 'extract': 'expression'},
            r'what\s+is\s+(.+)\s*(?:\+|\-|\*|\/)\s*(.+)': {'cmd': 'calculate', 'extract': 'expression'},
            r'set\s+(?:a\s+)?timer\s+(?:for\s+)?(\d+)\s*(?:seconds?|minutes?|hours?)?': {'cmd': 'timer', 'extract': 'seconds'},
            r'timer\s+(?:for\s+)?(\d+)\s*(?:seconds?|minutes?|hours?)?': {'cmd': 'timer', 'extract': 'seconds'},
            r'alarm\s+(?:for\s+)?(.+)': {'cmd': 'alarm', 'extract': 'time'},
            r'remind\s+me\s+(?:to\s+)?(.+)\s+(?:at\s+)?(.+)': {'cmd': 'reminder', 'extract': 'text', 'extract2': 'time'},
            r'notify\s+(?:me\s+)?(?:that\s+)?(.+)': {'cmd': 'notify', 'extract': 'message'},
            r'notification\s+(.+)': {'cmd': 'notify', 'extract': 'message'},
            r'run\s+(?:the\s+)?command\s+(.+)': {'cmd': 'run', 'extract': 'command'},
            r'execute\s+(.+)': {'cmd': 'run', 'extract': 'command'},
            r'download\s+(.+)': {'cmd': 'download', 'extract': 'url'},
            r'wifi\s+(on|off)': {'cmd': 'wifi', 'action': 'match'},
            r'bluetooth\s+(on|off)': {'cmd': 'bluetooth', 'action': 'match'},
            r'copy\s+(.+)\s+to\s+clipboard': {'cmd': 'clipboard', 'action': 'copy', 'extract': 'text'},
            r'paste\s+from\s+clipboard': {'cmd': 'clipboard', 'action': 'paste'},

            # Quick apps
            r'open\s+(?:the\s+)?calculator': {'cmd': 'calculator'},
            r'open\s+(?:the\s+)?notepad': {'cmd': 'notepad'},
            r'open\s+(?:the\s+)?terminal': {'cmd': 'terminal'},
            r'open\s+(?:the\s+)?file\s+manager': {'cmd': 'file_manager'},
            r'open\s+(?:the\s+)?explorer': {'cmd': 'file_manager'},

            # Fun
            r'tell\s+(?:me\s+)?(?:a\s+)?joke': {'cmd': 'joke'},
            r'joke': {'cmd': 'joke'},
            r'random\s+quote': {'cmd': 'quote'},
            r'news': {'cmd': 'news'},
            r'latest\s+news': {'cmd': 'news'},
            r'define\s+(.+)': {'cmd': 'define', 'extract': 'word'},
            r'what\s+(?:is\s+)?(?:the\s+)?meaning\s+of\s+(.+)': {'cmd': 'define', 'extract': 'word'},

            # Dictation
            r'start\s+dictation': {'cmd': 'dictate'},
            r'dictation\s+mode': {'cmd': 'dictate'},
            r'type\s+what\s+I\s+say': {'cmd': 'dictate'},

            # Translate
            r'translate\s+(.+)\s+to\s+(.+)': {'cmd': 'translate', 'extract': 'text', 'extract2': 'lang'},

            # Dictionary
            r'look\s+up\s+(.+)\s+in\s+(?:the\s+)?dictionary': {'cmd': 'dictionary', 'extract': 'word'},
        }

    def parse_and_execute(self, text, system_controller):
        """Parse text command and execute via system controller"""
        text_lower = text.lower().strip()

        # Remove wake word if present
        wake_words = ['jarvis', 'hey jarvis', 'ok jarvis', 'yo jarvis']
        for wake in wake_words:
            if text_lower.startswith(wake):
                text_lower = text_lower[len(wake):].strip()
                break

        # Try to match command patterns
        for pattern, action in self.command_patterns.items():
            match = re.search(pattern, text_lower)
            if match:
                params = {}

                # Extract parameters based on action config
                if 'extract' in action:
                    group_idx = 1
                    if action.get('extract') == 'app':
                        params['app'] = match.group(1).strip()
                    elif action.get('extract') == 'text':
                        params['text'] = match.group(1).strip()
                    elif action.get('extract') == 'query':
                        params['query'] = match.group(1).strip()
                    elif action.get('extract') == 'path':
                        params['path'] = match.group(1).strip()
                    elif action.get('extract') == 'source':
                        params['source'] = match.group(1).strip()
                    elif action.get('extract') == 'dest':
                        params['dest'] = match.group(2).strip() if len(match.groups()) > 1 else ''
                    elif action.get('extract') == 'command':
                        params['command'] = match.group(1).strip()
                    elif action.get('extract') == 'url':
                        params['url'] = match.group(1).strip()
                    elif action.get('extract') == 'expression':
                        params['expression'] = match.group(1).strip()
                    elif action.get('extract') == 'seconds':
                        params['seconds'] = int(match.group(1))
                    elif action.get('extract') == 'time':
                        params['time'] = match.group(1).strip()
                    elif action.get('extract') == 'word':
                        params['word'] = match.group(1).strip()
                    elif action.get('extract') == 'location':
                        params['location'] = match.group(1).strip() if match.group(1) else ''
                    elif action.get('extract') == 'target':
                        params['target'] = match.group(1).strip()
                    elif action.get('extract') == 'host':
                        params['host'] = match.group(1).strip()
                    elif action.get('extract') == 'content':
                        params['content'] = match.group(1).strip()
                    elif action.get('extract') == 'message':
                        params['message'] = match.group(1).strip()
                    elif action.get('extract') == 'old':
                        params['old'] = match.group(1).strip()
                    elif action.get('extract') == 'new':
                        params['new'] = match.group(2).strip() if len(match.groups()) > 1 else ''
                    elif action.get('extract') == 'button':
                        btn = match.group(1).strip().lower() if match.group(1) else 'left'
                        params['button'] = btn if btn in ['left', 'right', 'middle'] else 'left'
                    elif action.get('extract') == 'direction':
                        params['direction'] = match.group(1).strip()
                    elif action.get('extract') == 'amount':
                        params['amount'] = int(match.group(1)) if match.group(1).isdigit() else 3
                    elif action.get('extract') == 'lang':
                        params['lang'] = match.group(2).strip() if len(match.groups()) > 1 else 'en'

                # Handle action parameter
                if 'action' in action:
                    if action['action'] == 'match':
                        params['action'] = match.group(1).strip().lower()
                    elif action['action'] == 'match2':
                        params['amount'] = int(match.group(2)) if len(match.groups()) > 1 and match.group(2).isdigit() else 3
                    else:
                        params['action'] = action['action']

                # Execute command
                return system_controller.execute(action['cmd'], params)

        # No command matched - return None to let AI brain handle it
        return None
