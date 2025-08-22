# Jarvis Voice Assistant

Jarvis is a simple voice-activated desktop assistant built with Python. It uses speech recognition to listen for commands and can open popular websites, respond with speech, and be easily extended for more tasks.

## Features
- Listens for the wake word "Jarvis"
- Opens Google, Facebook, YouTube, LinkedIn in your browser
- Responds to you using text-to-speech
- Easy to extend for more commands

## Requirements
- Python 3.7+
- `speechrecognition`
- `pyttsx3`
- `webbrowser` (standard library)

## Installation
1. Clone this repository:
   ```
   git clone https://github.com/shivamkrgupta-code/Jarvis--voice-assistant.git
   ```
2. Navigate to the project folder:
   ```
   cd Jarvis--voice-assistant
   ```
3. (Optional) Create and activate a virtual environment:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   ```
4. Install dependencies:
   ```
   pip install speechrecognition pyttsx3
   ```

## Usage
Run the main script:
```
python main.py
```
Speak "Jarvis" to activate, then say a command (e.g., "open google").

## Contributing
Pull requests are welcome! For major changes, please open an issue first to discuss what you would like to change.

## License
This project is open source and available under the MIT License.
