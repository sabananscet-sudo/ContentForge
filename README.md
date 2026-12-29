# ContentForge - AI Caption Generator

ContentForge is a beginner-friendly Python CLI application that uses the Google Gemini API to generate short social media captions from a topic entered by the user.

## Features

- Uses the Google Gemini API
- Generates 3 caption options
- Fun, professional, and casual tones
- Secure API key handling using `.env`
- Handles empty topics
- Handles API errors
- Supports a `quit` command

## Technologies Used

- Python
- Google Gemini API
- Google GenAI Python SDK
- python-dotenv
## Setup

### 1. Install the required packages

```bash
pip install google-genai python-dotenv
### 2. Create a `.env` file

Create a file named `.env` in the project folder and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
### 3. Run the application

Open the VS Code terminal and run:

```bash
python generate_caption.py
## Example

```text
✨ ContentForge - AI Caption Generator
Generate short social media captions using Gemini.
Type 'quit' to exit.

Enter a topic: College Hackathon

✨ Generated Captions:

Caption 1:
🚀 Turning ideas into impact! Let's build, innovate, and create!

Caption 2:
💡 Great ideas become meaningful solutions when creativity meets technology.

Caption 3:
🔥 Code, creativity, teamwork, and good vibes — that's hackathon life!

Enter a topic: quit

👋 Goodbye! Thanks for using ContentForge.
## Security

The Gemini API key is stored in a `.env` file and is excluded from Git using `.gitignore`.

Never commit or share the `.env` file.

If an API key is accidentally exposed, revoke it immediately and create a new one.
## Learning Outcome

This project helped me learn how to make an LLM API call from Python, securely manage API keys using environment variables, accept user input, generate AI content, and handle common API errors.
## Internship

This project was built during the remote [generative AI internship](https://www.skill-me-intern.in/internships/generative-ai?utm_source=github&utm_medium=readme&utm_campaign=project_readme) at [SkillMe](https://www.skill-me-intern.in/?utm_source=github&utm_medium=readme). Each weekly milestone was reviewed and approved by the SkillMe team.

[![SkillMe generative AI internship](https://img.shields.io/static/v1?label=SkillMe&message=generative%20AI%20internship&color=4f46e5)](https://www.skill-me-intern.in/portfolio.html?student_id=3653)

Verified Proof of Work: https://www.skill-me-intern.in/portfolio.html?student_id=3653
