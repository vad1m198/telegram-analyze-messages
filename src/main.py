import asyncio
import json
import os
from datetime import datetime # Added for timestamp
from telegram_client import get_unread_messages
from message_saver import _message_to_dict # Only _message_to_dict is needed now
from openai_client import initialize_openai_client, summarize_messages

async def main():
    """
    Main function to run the application.
    """
    config_path = 'config.json'
    if not os.path.exists(config_path):
        print(f"Error: {config_path} not found. Please create it from config.json.example.")
        return

    with open(config_path, 'r') as f:
        config = json.load(f)

    api_id = config.get('telegram_api_id')
    api_hash = config.get('telegram_api_hash')
    chat_name = config.get('chat_name')
    output_folder = config.get('output_folder', './output')
    last_read_message_id = config.get('last_read_message_id', 0)
    openai_api_key = config.get('openai_api_key')
    summarize_output = config.get('summarize_output', False)
    summarization_chunk_size = config.get('summarization_chunk_size', 1500)

    if not all([api_id, api_hash, chat_name]):
        print("Error: Please ensure telegram_api_id, telegram_api_hash, and chat_name are set in config.json.")
        return

    messages = await get_unread_messages(api_id, api_hash, chat_name, last_read_message_id)
    print(f"Retrieved {len(messages)} messages from Telegram API.")

    if messages:
        # Original messages are no longer saved to a file.
        # Update last_read_message_id
        max_message_id = max(m.id for m in messages)
        if max_message_id > last_read_message_id:
            config['last_read_message_id'] = max_message_id
            with open(config_path, 'w') as f:
                json.dump(config, f, indent=4)
            print(f"Updated last_read_message_id to {max_message_id} in config.json.")

        if summarize_output:
            openai_client = initialize_openai_client(openai_api_key)
            if openai_client:
                print("\nAttempting to summarize messages with OpenAI...")
                # Convert Telethon message objects to dicts for summarization
                messages_for_openai = [_message_to_dict(m) for m in messages]
                summary = summarize_messages(openai_client, messages_for_openai, summarization_chunk_size)
                
                if summary and "Error" not in summary: # Check if summarization was successful
                    if not os.path.exists(output_folder):
                        os.makedirs(output_folder)
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    summary_filename = f"{chat_name}_summary_{timestamp}.txt"
                    summary_filepath = os.path.join(output_folder, summary_filename)
                    with open(summary_filepath, 'w', encoding='utf-8') as f:
                        f.write(summary)
                    print(f"\n=== OpenAI Summary Saved to {summary_filepath} ===")
                    print(summary)
                else:
                    print(f"\nOpenAI summarization failed or returned an error: {summary}")
            else:
                print("Skipping summarization due to missing or invalid OpenAI API key.")
    else:
        print("No new messages found or an error occurred.")

if __name__ == "__main__":
    asyncio.run(main())
