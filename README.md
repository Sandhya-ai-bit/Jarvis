# Jarvis – Voice Assistant

A Python-based personal voice assistant that listens to voice commands and performs tasks such as opening websites, playing music, fetching news, and answering questions using OpenAI.

## Features

- **Voice Recognition:** Detects the wake word "Jarvis" and listens for voice commands.
- **Website Navigation:** Opens Google, YouTube, LinkedIn, and Facebook.
- **Music Playback:** Plays songs from a predefined music library.
- **News Updates:** Fetches and reads top headlines using NewsAPI.
- **AI-Powered Responses:** Uses OpenAI to answer general questions.
- **Text-to-Speech:** Converts responses into spoken audio.

## Tech Stack

- Python
- SpeechRecognition
- PyAudio
- pyttsx3
- OpenAI API
- Requests
- Python-dotenv

## Project Structure

```text
Jarvis/
│
├── main.py
├── clients.py
├── musiclibrary.py
├── .env.example
├── .gitignore
└── README.md
```

## Installation and Setup

**1. Clone the repository**

```bash
git clone <your-repository-url>
```

**2. Navigate to the project directory**

```bash
cd Jarvis
```

**3. Create and activate a virtual environment**

```bash
python -m venv .venv
```

Windows:

```bash
.venv\Scripts\activate
```

**4. Install the required packages**

```bash
pip install SpeechRecognition PyAudio pyttsx3 requests python-dotenv openai
```

**5. Configure API keys**

Create a `.env` file in the project directory and add:

```env
NEWS_API_KEY=your_news_api_key
OPENAI_API_KEY=your_openai_api_key
```

**6. Run Jarvis**

```bash
python main.py
```

Say "Jarvis" to activate the assistant and give your voice command.

## Security

- API keys are stored in environment variables.
- The `.env` file is excluded using `.gitignore`.
- Never upload private API keys to GitHub.

## Future Improvements

- Add more voice commands.
- Improve error handling.
- Expand the music library.
- Introduce additional AI-powered features.


# Jarvis – Personal Voice Assistant

Jarvis is a Python-based personal voice assistant that interacts with users through voice commands. It can perform everyday tasks such as opening websites, playing music, fetching news headlines, and answering general questions using OpenAI.

## Features

- **Voice Recognition:** Detects the wake word "Jarvis" and listens for voice commands.
- **Website Navigation:** Opens Google, YouTube, LinkedIn, and Facebook.
- **Music Playback:** Plays songs from a predefined music library.
- **News Updates:** Fetches and reads the latest US top headlines using NewsAPI.
- **AI-Powered Responses:** Uses OpenAI API to answer general questions.
- **Text-to-Speech:** Converts responses into spoken audio.

## Tech Stack

- Python
- SpeechRecognition
- PyAudio
- pyttsx3
- OpenAI API
- Requests
- Python-dotenv

## Project Structure

```text
Jarvis/
│
├── main.py
├── clients.py
├── musiclibrary.py
├── .env.example
├── .gitignore
└── README.md
```

## Requirements

Before running Jarvis, make sure you have:

- Python installed.
- A working microphone.
- An active internet connection.
- An OpenAI API key.
- A NewsAPI key for news functionality.

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Sandhya-ai-bit/Jarvis.git
```

### 2. Navigate to the Project Folder

```bash
cd Jarvis
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install SpeechRecognition PyAudio pyttsx3 requests python-dotenv openai
```

### 5. Configure API Keys

Create a `.env` file in the root project folder.

Add your API keys:

```env
NEWS_API_KEY=your_news_api_key
OPENAI_API_KEY=your_openai_api_key
```

- Get an OpenAI API key from https://platform.openai.com/api-keys
- Get a NewsAPI key from https://newsapi.org/

**Important:** Never share or upload your actual API keys. Keep your `.env` file private.

### 6. Run Jarvis

```bash
python main.py
```

## How to Use

1. Run the application.
2. Wait for the initialization message.
3. Say **"Jarvis"** to activate the assistant.
4. Speak your command after Jarvis responds.

### Example Voice Commands

| Voice Command | Action |
|---|---|
| "Open Google" | Opens Google |
| "Open YouTube" | Opens YouTube |
| "Open LinkedIn" | Opens LinkedIn |
| "Play [song name]" | Plays a song from the music library |
| "News" | Reads the latest headlines |
| "What is Python?" | Gets an AI-powered response |
| "Exit" or "Stop" | Closes the assistant |

## Security

- API keys are managed through environment variables.
- The `.env` file is excluded using `.gitignore`.
- The `.env.example` file contains placeholder values only.
- Never commit private credentials to GitHub.

## Future Improvements

- Add support for more voice commands.
- Improve error handling.
- Expand the music library.
- Introduce additional AI-powered capabilities.

## Author

Developed as a personal Python project to explore voice recognition, automation, text-to-speech, and AI integration.


**Built with Python**