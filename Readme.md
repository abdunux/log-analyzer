# 🔍 Log Analyzer AI

> An AI-powered log analysis tool that transforms raw system logs into clear, actionable security reports written in natural language.

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![FastAPI](https://img.shields.io/badge/FastAPI-0.100+-green?logo=fastapi)
![Groq](https://img.shields.io/badge/LLM-Groq%20Llama3-orange)
![License](https://img.shields.io/badge/License-MIT-purple)

---

## 🎯 About the Project

System logs are often difficult to read and contain thousands of technical entries such as:

```text
Jan 15 03:42:17 server sshd[1234]: Failed password for root from 185.220.101.45 port 4444 ssh2
Jan 15 03:42:20 server sshd[1234]: Accepted password for root from 185.220.101.45 port 4444 ssh2
```

**Log Analyzer AI** automatically analyzes these logs and generates a human-readable security report:

> ⚠️ **Critical Alert:** A brute-force attack was detected from IP `185.220.101.45`. After three failed login attempts within three seconds, the attacker successfully gained root access. **Recommended action:** Immediately block the IP address and change the root password.

---

## ✨ Features

* 📂 **Log File Upload** — Supports `.log` and `.txt` files
* 🔍 **Automatic Threat Detection** — Detects brute-force attacks, intrusions, unauthorized access attempts, and firewall events
* 🧠 **LLM-Powered Analysis** — Generates natural language reports using Llama 3 through Groq
* ⚠️ **Severity Classification** — Categorizes events as `INFO`, `LOW`, `MEDIUM`, `HIGH`, or `CRITICAL`
* ✅ **Actionable Recommendations** — Provides concrete remediation steps for each detected threat
* 🖥️ **Modern Web Interface** — Clean and intuitive UI with a cybersecurity-inspired design

---

## 🛠️ Tech Stack

| Component     | Technology                |
| ------------- | ------------------------- |
| Backend       | Python 3.10+ / FastAPI    |
| LLM           | Groq API (Llama 3)        |
| Parsing       | Python / Regex            |
| Frontend      | HTML5 / CSS3 / JavaScript |
| Server        | Uvicorn                   |
| Configuration | python-dotenv             |

---

## 📁 Project Structure

```text
log-analyzer/
├── app/
│   ├── __init__.py
│   ├── parser.py
│   ├── analyzer.py
│   └── main.py
├── templates/
│   └── index.html
├── static/
│   ├── style.css
│   └── app.js
├── data/
│   └── sample.log
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/abdunux/log-analyzer.git
cd log-analyzer
```

### 2. Create a Virtual Environment

```bash
python3 -m venv venv

# Linux / macOS
source venv/bin/activate

# Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure the API Key

Create a `.env` file in the project root:

```bash
touch .env
```

Add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key_here
```

Get a free API key from https://console.groq.com

### 5. Start the Server

```bash
uvicorn app.main:app --reload
```

### 6. Open the Application

Open your browser and navigate to:

```text
http://127.0.0.1:8000
```

---

## 🚀 Usage

1. Open the web interface at `http://127.0.0.1:8000`
2. Upload a `.log` or `.txt` file
3. Click **Analyze**
4. Review the AI-generated security report

> You can also use the provided sample log file for testing purposes.

---

## 📊 Example Generated Report

```text
📋 SUMMARY

Suspicious activity was detected on the server between 03:42 and 11:05.
A successful SSH brute-force attack was identified, followed by multiple
unauthorized login attempts using invalid usernames.

⚠️ ALERTS

[CRITICAL] Successful SSH brute-force attack — IP: 185.220.101.45 — User: root
[MEDIUM] Invalid user login attempt — IP: 203.0.113.99 — User: admin
[LOW] Firewall blocked incoming connection — IP: 10.0.0.5

🔍 ANALYSIS

The IP address 185.220.101.45 performed three failed login attempts
within three seconds before successfully obtaining root access.
This behavior is consistent with an automated brute-force attack.

✅ RECOMMENDATIONS

1. Block IP address 185.220.101.45 immediately using UFW
2. Change the root password and disable root SSH login
3. Enable SSH key-based authentication
4. Install Fail2Ban to automatically block suspicious IP addresses
```

---

## 🔒 Security

* API keys are stored securely in `.env` files and never hardcoded
* Uploaded files are deleted immediately after analysis
* No user data is stored on the server

---

## 🗺️ Roadmap

* [ ] Windows Event Viewer log support
* [ ] PDF report export
* [ ] Analysis history dashboard
* [ ] Multi-file correlation and pattern detection
* [ ] Multilingual support (EN / FR / AR)

---

## 👤 Author

**Chettab Abderrahmane**
Cybersecurity Student

[![GitHub](https://img.shields.io/badge/GitHub-abdunux-black?logo=github)](https://github.com/abdunux)

---

## 📄 License

This project is licensed under the MIT License. Feel free to use, modify, and distribute it.
