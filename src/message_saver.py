import json
import csv
import os
from datetime import datetime

def save_messages(messages, output_format, output_folder, chat_name):
    """
    Saves messages to a file in the specified format.
    """
    if not os.path.exists(output_folder):
        os.makedirs(output_folder)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = f"{chat_name}_{timestamp}.{output_format}"
    filepath = os.path.join(output_folder, filename)

    if output_format == 'json':
        _save_as_json(messages, filepath)
    elif output_format == 'csv':
        _save_as_csv(messages, filepath)
    else:
        _save_as_txt(messages, filepath)

    print(f"Saved {len(messages)} messages to {filepath}")

def _save_as_json(messages, filepath):
    with open(filepath, 'w', encoding='utf-8') as f:
        json.dump([_message_to_dict(m) for m in messages], f, ensure_ascii=False, indent=4)

def _save_as_csv(messages, filepath):
    with open(filepath, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['message_id', 'sender', 'timestamp', 'content'])
        for message in messages:
            msg_dict = _message_to_dict(message)
            writer.writerow([msg_dict['message_id'], msg_dict['sender'], msg_dict['timestamp'], msg_dict['content']])

def _save_as_txt(messages, filepath):
    with open(filepath, 'w', encoding='utf-8') as f:
        for message in messages:
            msg_dict = _message_to_dict(message)
            f.write(f"ID: {msg_dict['message_id']}\n")
            f.write(f"From: {msg_dict['sender']}\n")
            f.write(f"Date: {msg_dict['timestamp']}\n")
            f.write(f"Message: {msg_dict['content']}\n")
            f.write("-" * 20 + "\n")

def _message_to_dict(message):
    content = message.text if message.text else message.raw_text
    if content is None:
        if hasattr(message, 'media') and message.media:
            if hasattr(message.media, 'caption') and message.media.caption:
                content = message.media.caption
            elif hasattr(message.media, 'photo') and message.media.photo:
                content = '[Photo]'
            elif hasattr(message.media, 'document') and message.media.document:
                content = f'[Document: {message.media.document.mime_type}]'
            elif hasattr(message.media, 'video') and message.media.video:
                content = '[Video]'
            elif hasattr(message.media, 'webpage') and message.media.webpage:
                content = f'[Web Page: {message.media.webpage.display_url}]'
            elif hasattr(message.media, 'sticker') and message.media.sticker:
                content = '[Sticker]'
            else:
                content = '[Media]'
        elif hasattr(message, 'action') and message.action:
            content = f'[Service Message: {type(message.action).__name__}]'
        else:
            content = '[Non-text message]'

    return {
        'message_id': message.id,
        'sender': message.sender_id,
        'timestamp': message.date.isoformat(),
        'content': content
    }
