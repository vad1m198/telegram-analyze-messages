import asyncio
from telethon import TelegramClient
from telethon.errors import SessionPasswordNeededError
from telethon.tl.functions.messages import GetHistoryRequest
from telethon.tl.types import PeerUser, PeerChat, PeerChannel

async def get_unread_messages(api_id, api_hash, chat_name, last_read_message_id):
    """
    Connects to Telegram and fetches unread messages from a specific chat.
    """
    client = TelegramClient('anon', api_id, api_hash)
    messages = []

    async with client:
        try:
            entity = await client.get_entity(chat_name)

            # client.iter_messages handles pagination and fetches all messages
            # with an ID greater than last_read_message_id.
            async for message in client.iter_messages(entity, min_id=last_read_message_id, limit=100, reverse=True):
                messages.append(message)
        except Exception as e:
            print(f"An error occurred: {e}")
            return None

    return messages
