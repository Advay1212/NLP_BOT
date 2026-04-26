# 🤖 Jarvis - AI Voice Assistant

A Python-based AI voice assistant named **Jarvis** that can perform various tasks through voice commands. Built with speech recognition, OpenAI GPT, Selenium, and multiple APIs.

---

## ✨ Features

### 🎙️ Voice Interaction
- **Speech Recognition** - Listen and understand voice commands in English
- **Text-to-Speech** - Responds with natural voice using Brian (British English) via Selenium TTS
- **Clap Detection** - Wake up Jarvis by clapping
- **Wake Up Command** - Alternative wake-up via voice command "wake up"

### 🧠 AI Brain (OpenAI GPT-3)
- **Conversational AI** - Chat naturally with Jarvis using OpenAI's `text-davinci-002`
- **Q&A Mode** - Ask "what is", "where is", "question", or "answer" for factual responses
- **Chat Memory** - Maintains conversation history in chat logs

### 🌐 Online Operations
| Command | Description |
|---------|-------------|
| YouTube | Play any video on YouTube |
| Google Search | Search anything on Google |
| Wikipedia | Get summaries from Wikipedia |
| WhatsApp | Send instant messages |
| Email | Send emails via Gmail SMTP |
| Weather | Get real-time weather reports |
| News | Latest news headlines |
| Movies | Trending movies list |
| Jokes | Random dad jokes |
| Advice | Random life advice |
| IP Address | Find your public IP |

### 💻 System Operations
- Open Notepad++
- Open Discord
- Open Command Prompt
- Open Camera
- Open Calculator

---

## 📁 Project Structure

```
AI JARVIS USING PYTHON TUT/
├── .gitignore              # Git ignore rules
├── README.md               # This file
├── Jarvis.py               # Main entry point with clap detection
├── main.py                 # Alternative entry with text commands
├── utils.py                # Opening text responses
├── whatsapp.py             # WhatsApp integration
├── Body/
│   ├── Listen.py           # Speech recognition & translation
│   └── Speak.py            # Text-to-speech (Windows & Chrome)
├── Brain/
│   ├── AIBrain.py          # OpenAI conversational AI
│   └── Qna.py              # OpenAI Q&A mode
├── Features/
│   ├── Clap.py             # Clap detection for wake-up
│   └── Wakeup.py           # Voice wake-up detection
├── functions/
│   ├── online_ops.py       # Online operations (APIs)
│   └── os_ops.py           # System operations
├── Data/
│   └── Api.txt             # OpenAI API key storage
├── DataBase/
│   ├── chat_log.txt        # Conversation history
│   ├── qna_log.txt         # Q&A history
│   └── chromedriver.exe    # ChromeDriver for Selenium
└── Arms/, Automations/, Structures/  # Additional modules
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- Chrome Browser
- Microphone

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/Advay1212/NLP_BOT.git
   cd NLP_BOT
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up ChromeDriver**
   - Download ChromeDriver matching your Chrome version
   - Place it in `DataBase/chromedriver.exe`

4. **Configure environment variables**
   Create a `.env` file in the root directory:
   ```env
   USER=YourName
   BOTNAME=Jarvis
   NEWS_API_KEY=your_newsapi_key
   OPENWEATHER_APP_ID=your_openweather_key
   TMDB_API_KEY=your_tmdb_key
   EMAIL=your_email@gmail.com
   PASSWORD=your_app_password
   ```

5. **Add OpenAI API Key**
   - Paste your OpenAI API key in `Data/Api.txt`

6. **Run Jarvis**
   ```bash
   python Jarvis.py
   ```

---

## 🛠️ Requirements

```
openai
python-dotenv
speechrecognition
pyttsx3
selenium
googletrans==3.1.0a0
pywhatkit
wikipedia
requests
pyaudio
```

---

## 🎮 Usage

### Wake Up Jarvis
- **Clap** near your microphone, or
- Say **"wake up"** when listening

### Example Commands
```
"What is the weather today?"
"Search on Google Python tutorials"
"Play on YouTube Imagine Dragons"
"Send WhatsApp message to 9876543210"
"Tell me a joke"
"Open notepad"
"What's my IP address?"
"Thanks Jarvis"
```

### Exit
Say **"exit"** or **"stop"** to shut down Jarvis.

---

## 🔑 API Keys Required

| Service | Website |
|---------|---------|
| OpenAI | https://platform.openai.com/api-keys |
| NewsAPI | https://newsapi.org |
| OpenWeatherMap | https://openweathermap.org/api |
| TMDB | https://www.themoviedb.org/settings/api |

---

## ⚙️ Configuration

### Customizing Paths
Edit `functions/os_ops.py` to update application paths:
```python
paths = {
    'notepad': "C:\\Program Files\\Notepad++\\notepad++.exe",
    'discord': "C:\\Users\\...\\Discord.exe",
    'calculator': "C:\\Windows\\System32\\calc.exe"
}
```

### Voice Settings
Modify `Body/Speak.py` to change:
- Voice accent (currently British English / Brian)
- Speech rate
- ChromeDriver options

---

## 📝 Notes

- The assistant uses **Selenium** with ChromeDriver for advanced TTS - ensure Chrome is installed
- For WhatsApp messaging, keep your phone connected to internet
- Email functionality requires Gmail App Password (not regular password)
- Chat logs are stored in `DataBase/chat_log.txt` and `DataBase/qna_log.txt`

---

## 🤝 Contributing

Feel free to fork this repository and submit pull requests for new features or improvements!

---

## 📄 License

This project is open-source and available for personal use.

---

## 🙏 Acknowledgments

- OpenAI for GPT-3 API
- Google Speech Recognition API
- Various free APIs used for online operations

---

**Made with ❤️ by Advay**

