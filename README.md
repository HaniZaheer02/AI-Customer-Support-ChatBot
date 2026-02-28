# AI Customer Support Chatbot

A simple AI-powered customer support chatbot built with **Python (FastAPI)** for the backend and **HTML/CSS/JS** for the frontend. It uses basic natural language processing (sequence matching) to understand user intents and stores conversation history in an SQLite database.

## 📂 Project Structure

- **main.py**: The API server (FastAPI) that handles chat requests.
- **intents.py**: Contains the training data (intents) and the logic to detect what the user is asking.
- **database.py**: Handles saving chat history to `chat.db`.
- **index.html**: The user interface for the chat.
- **style.css**: Styling for the chat interface.

## 🚀 How to Run

### 1. Prerequisites
Make sure you have Python installed.

### 2. Install Dependencies
Open your terminal in the project folder and run:

```bash
pip install fastapi uvicorn
```

### 3. Start the Backend Server
Run the following command in your terminal to start the API:

```bash
uvicorn main:app --reload
```

You should see a message saying: `Uvicorn running on http://127.0.0.1:8000`.

### 4. Open the Frontend
Simply double-click the **`index.html`** file in your folder to open it in your web browser.

## 💬 Example Commands

Try asking the bot these questions:

- **Pricing**: "How much does it cost?", "What is the price?"
- **Services**: "What services do you offer?", "What do you provide?"
- **Onboarding**: "How do I start?", "Setup process"
- **Support**: "I need help", "Contact support"
- **Human Agent**: "I want to talk to a human"

## 📝 Notes
- The chat history is automatically saved to `chat.db`.
- If the bot is unsure, it will give a fallback response.