# Telegram Unread Message Collector

## Overview

This tool collects unread messages from a specified Telegram chat where the user is a member and saves these messages to a file. The Telegram chat name is configurable and stored in the application settings.

## Features

- Fetches unread messages from a specific Telegram chat.
- Summarizes fetched messages using OpenAI API and saves the summary to a file.
- Configurable chat name and other settings via a `config.json` file.
- Basic error handling.

## OpenAI Configuration

To enable message summarization, you need an OpenAI API key.

1.  **Obtain an OpenAI API Key:**
    - Visit the [OpenAI website](https://platform.openai.com/account/api-keys) and create an account or log in.
    - Generate a new secret API key.

2.  **Configure `config.json`:**
    - Open your `config.json` file.
    - Add your OpenAI API key to the `openai_api_key` field.
    - Set `summarize_output` to `true` to enable summarization.
    - Optionally, adjust `summarization_chunk_size` (default is 1500 messages per chunk).

    Example `config.json` snippet:
    ```json
    {
      "telegram_api_id": "YOUR_API_ID",
      "telegram_api_hash": "YOUR_API_HASH",
      "chat_name": "ExampleChatName",
      "output_format": "json",
      "output_folder": "./output",
      "last_read_message_id": 0,
      "openai_api_key": "sk-YOUR_OPENAI_API_KEY",
      "summarize_output": true,
      "summarization_chunk_size": 1500
    }
    ```

## Setup and Usage

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd telegram-analyze-messages
    ```

2.  **Create a virtual environment and install dependencies:**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```
	
3.  **Configure the application:**
    - Create a `config.json` file from the `config.json.example`.
    - Open `config.json` and fill in your `telegram_api_id`, `telegram_api_hash`, and the `chat_name` you want to monitor.

4.  **Run the application:**
    ```bash
    python src/main.py
    ```

5.	**One command run on Windows:**
	```bash
	python -m venv venv && (venv\Scripts\activate && pip install -r requirements.txt && python src/main.py)
	```

The OpenAI summary will be saved in the `output` directory.



