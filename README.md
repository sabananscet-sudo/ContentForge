# ContentForge – Prompt-Powered Content Generator

ContentForge is a Gemini-powered content generation tool that creates different types of content using reusable prompt templates.

## 🚀 Week 2 Features

- 📝 Social media caption generation
- 🐦 Tweet generation
- 📰 Structured blog outline generation
- 🎯 Reusable prompt templates
- 🧠 System prompt for consistent content generation
- ✨ Few-shot examples for improved tweet formatting
- 📚 Content history tracking
- 💾 JSON-based history persistence
- 🔄 Regenerate previous requests with modified instructions
- 🔐 Secure API key management using `.env`
- ⚠️ Error handling for API and input issues

## 🛠️ Technologies Used

- Python
- Google Gemini API
- `python-dotenv`
- JSON
- Object-Oriented Programming

## 📂 Project Structure

```text
ContentForge/
│
├── .env
├── .gitignore
├── generate_caption.py
├── prompts.py
├── history.json
└── README.md
```

> `history.json` and `.env` are excluded from GitHub using `.gitignore`.

## ▶️ How to Run

### 1. Install dependencies

```bash
pip install google-genai python-dotenv
```

### 2. Configure the API key

Create a `.env` file in the project folder:

```text
GEMINI_API_KEY=your_api_key_here
```

### 3. Run ContentForge

```bash
python generate_caption.py
```

## 📋 Available Options

```text
1) Caption
2) Tweet
3) Blog outline
4) View history
5) Regenerate last request
6) Quit
```

## 🧠 Prompt Engineering

Week 2 focuses on designing reusable prompts rather than simply calling an API.

ContentForge uses:

- A consistent system prompt
- Parameterized prompt templates
- Few-shot examples for tweets
- Structured formatting instructions
- Modified prompts for regeneration

## 📚 Content History

Each generated piece stores:

- Content type
- Topic
- Generated output
- Timestamp

The history is saved to `history.json` and loaded again when the application starts, allowing previous generations to persist across sessions.

## 🎯 Learning Outcomes

Through this project, I practiced:

- Designing reusable prompt templates
- Writing system prompts
- Using few-shot prompting
- Structuring model outputs
- Managing generated content history
- Persisting application data using JSON
- Improving generated results through prompt modification
- Secure API key management
- Building a practical Generative AI application
