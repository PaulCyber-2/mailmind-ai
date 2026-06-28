# 📬 MailMind AI

> **An AI-powered email productivity assistant built with Python and FastAPI.**

MailMind AI is a web application that connects securely to Gmail, analyzes emails using Artificial Intelligence, summarizes important information, detects priorities, and suggests actions to help users manage their inbox more efficiently.

---

## 🚀 Features

* 🔐 Secure Gmail authentication with OAuth 2.0
* 📧 Automatic email retrieval
* 🤖 AI-powered email summarization
* 🔴 Automatic priority classification
* 📌 Suggested actions for every email
* ⚡ Fast web dashboard built with FastAPI
* 💾 Local cache using SQLite
* 🔄 Multi-provider AI support (Groq + Google Gemini)

---

## 🛠️ Technologies

* Python
* FastAPI
* Gmail API
* Google OAuth 2.0
* Groq API
* Google Gemini API
* SQLite
* HTML
* CSS
* Jinja2

---

## 📸 Screenshots

### Dashboard

> *(Add a screenshot here later)*

---

## 📂 Project Structure

```text
mailmind-ai/
│
├── templates/
├── static/
├── ai_summary.py
├── gmail_service.py
├── database.py
├── web_app.py
├── main.py
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

Clone the repository

```bash
git clone https://github.com/PaulCyber-2/mailmind-ai.git
```

Enter the project

```bash
cd mailmind-ai
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
python -m uvicorn web_app:app --reload
```

Open your browser

```
http://127.0.0.1:8000
```

---

## 🎯 Future Improvements

* 📅 Google Calendar integration
* 📂 Google Drive integration
* 💬 AI-generated email replies
* 📈 Productivity analytics dashboard
* 👥 Multi-user authentication
* ☁️ Cloud deployment
* 📱 Responsive mobile interface

---

## 👨‍💻 Author

**Luis Paul Mora García**

Statistics Student | Cybersecurity Technician | Python Developer

GitHub:
https://github.com/PaulCyber-2

---

## ⭐ Support

If you found this project interesting, consider giving it a ⭐ on GitHub.
