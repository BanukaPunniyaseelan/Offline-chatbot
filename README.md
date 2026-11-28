# Offline-chatbot
 * A terminal-based AI chatbot that runs entirely offline using Ollama and Llama3.2.
 * No API keys, no internet connection, no usage costs-just a local language model running on your own machine.

# Features
 - Interactive terminal chat with a locally hosted LLM.
 - Fully offline - your conversations never leave your machine.
 - Context-aware - remembers the full conversation history for coherent, multi-turn dialogue.
 - Simple, Lighweight codebase - easy to read. extend, and customize.
 - Graceful error handling so the chat loop doesn't crash mid-conversation

# Demo
  <img width="2731" height="482" alt="Capture" src="https://github.com/user-attachments/assets/cf2ad623-145d-44c6-9e35-f460d53a81e3" />

# Prerequisites
 - Python 3.10 or higher installed on your system.
 - Ollama installed - download from ollama.com.
 - The Llama 3.2 model pulled locally.

# Installation
 * Clone this reposltory :-   https://github.com/BanukaPunniyaseelan/Offline-chatbot.git
 * Install the Python dependency :-   pip install ollama
 * Pull the Llama3.2 model :-    !ollama pull llama3.2
 * Run the chatbot :-    python chatbot.py

# How It Works
 - The script initializes a conversation history with a system prompt ("You are a helpful assistant.").
 - Each time you type a message, it's a appended to the conversation and sent the locally running Llama3.2 model via the "ollama" Python library.
 - The model's response is printed to the terminal and also appended to the conversation history, so the bot retains context across turns.
 - The loops continues until you type "quit".
