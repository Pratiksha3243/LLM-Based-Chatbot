# 🤖 LLM-Based Chatbot using Python, Streamlit, Groq & LangChain

## 📌 Project Overview

This project is a simple interactive Large Language Model (LLM)-powered chatbot developed using Python, Streamlit, Groq API, and LangChain.

The chatbot accepts user messages and generates AI-powered responses using the GPT-OSS-20B model through the Groq API.

It also maintains conversation history during the active session, allowing users to have continuous conversations with the chatbot.

## ✨ Features

- Interactive chatbot interface using Streamlit.
- LLM integration using Groq API.
- AI-generated responses using GPT-OSS-20B.
- Conversation history management during the active session.
- Clear Chat functionality to reset the conversation.
- Simple and user-friendly interface.

## 🛠️ Technologies Used

- Python
- Streamlit
- Groq API
- GPT-OSS-20B
- LangChain
- LangChain Message Classes

## ⚙️ Installation and Setup

**1. Clone the repository**

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

**2. Navigate to the project folder**

```bash
cd YOUR_PROJECT_FOLDER
```

**3. Install dependencies**

```bash
pip install streamlit langchain-groq langchain-core python-dotenv
```

**4. Configure your Groq API key**

Create a `.env` file in the project folder:

```env
GROQ_API_KEY=your_groq_api_key
```

**5. Run the application**

```bash
streamlit run app.py
```

## 🔐 API Key Security

- Store your Groq API key in the `.env` file.
- Never upload your actual API key to GitHub.
- Add `.env` to `.gitignore`.

## 📚 Key Learnings

Through this project, I gained practical experience in:

- Integrating Large Language Models using Groq API.
- Working with LangChain message classes.
- Sending user prompts to an LLM and handling AI responses.
- Managing conversation history using Streamlit session state.
- Building interactive AI applications using Streamlit.

## 🚀 Future Improvements

- Add persistent conversation memory.
- Add multiple conversation management.
- Improve chatbot interface and user experience.
- Explore RAG-based chatbot functionality.

## 👩‍💻 Author

**Pratiksha Patil**

GitHub: [Pratiksha3243](https://github.com/Pratiksha3243)
