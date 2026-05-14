# 🕵️ ReconBot Pro: Bug Bounty Recon Assistant
This is an interactive, text-based Natural Language Processing (NLP) chatbot which is designed to assist cybersecurity researchers, bug bounty hunters, and ethical hackers during the initial reconnaissance and threat-modeling phase of security testing. 

This project was built as an academic assignment to demonstrate Object-Oriented Programming (OOP) and NLP concepts in Python.

## Advanced Features
* **Regex Keyword Extraction:** Utilizes Python's `re` library to intelligently parse user symptoms and map them to specific vulnerabilities, allowing for flexible, natural language input.
* **Contextual Memory (Statefulness):** The bot remembers the current context of the conversation. If a vulnerability is detected, the user can ask natural follow-up questions (e.g., "How do I test this?") to receive specific exploit payloads.
* **OOP Architecture:** Built using class inheritance, cleanly overriding a base template (`ChatbotBase`) to inject advanced logic.

## Vulnerabilities Detected
Currently, this can detect and provide testing payloads for:
1. **Cross-Site Scripting (XSS)**
2. **SQL Injection (SQLi)**
3. **Insecure Direct Object Reference (IDOR)**
4. **Hardware/IoT Interfacing Risks**

---

## Getting Started

### Prerequisites
You only need Python installed on your computer. No external libraries or PIP installations are required.
* Python 3.x

### Installation & Execution
1. Clone this repository to your local machine:
   ```bash
   git clone [https://github.com/UrmilaGurung1/NLP_Assisgnment.git](https://github.com/UrmilaGurung1/NLP_Assisgnment.git)

## How to Use the Application
  After program runs then the bot will ask: What are you seeing on the target? 

  You will interact with the bot by describing the symptoms in plain English.

# Testing XSS
1. Type : When I type my name, the text reflects on the page.
2. Bot warns you about XSS and asks if you want a payload 
3. Type : Yes
4. Bot provides the XSS testing payload.

# Testing SQLi
1. Type: I put a quote mark in the search bar and got a database syntax error.
2. Bot warns you about SQL Injection.
3. Type: How do I test this?
4. Bot provides the SQLi testing payload.

# Testing IDOR
1. Type: I changed the user_id parameter from 1 to 2 and saw someone else's profile.
2. Bot warns you about IDOR.
3. Type: What is the exploit?
4. Bot provides the IDOR testing methodology.

# Testing Hardware/IoT
1. Type: I found an exposed arduino with a serial port.
2. Bot warns you about Hardware interfacing risks.
3. Type: yes please
4. Bot provides UART/Serial connection advice.

# Shutting Down
To exit the applicaiton at any time, you can simply type 'quit', 'exit', 'stop' or 'bye'.