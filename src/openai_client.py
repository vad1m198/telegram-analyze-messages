import openai
import os

def initialize_openai_client(api_key):
    """
    Initializes and returns an OpenAI client.
    """
    if not api_key:
        print("Warning: OpenAI API key is missing. Summarization will be skipped.")
        return None
    try:
        client = openai.OpenAI(api_key=api_key)
        return client
    except Exception as e:
        print(f"Error initializing OpenAI client: {e}")
        return None

def summarize_messages(openai_client, messages_list, chunk_size=1500):
    """
    Summarizes a list of messages using the OpenAI API with a chunking strategy.
    """
    if not openai_client:
        return "OpenAI client not initialized. Skipping summarization."

    # Format messages into a single string
    messages_text = ""
    for message in messages_list:
        sender_id = message.get('sender', 'Unknown')
        content = message.get('content', '[Non-text message]')
        messages_text += f"[{sender_id}] {content}\n"

    # Split the conversation into chunks
    lines = messages_text.strip().split("\n")
    chunks = [
        "\n".join(lines[i:i+chunk_size])
        for i in range(0, len(lines), chunk_size)
    ]

    chunk_summaries = []
    for idx, chunk in enumerate(chunks):
        print(f"Summarizing chunk {idx+1}/{len(chunks)}...")
        try:
            response = openai_client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                    "role": "system",
                    "content": """You are a specialized financial assistant for crypto investors. Your task is to summarize conversations from group chats. You must identify and highlight key information, including all mentioned crypto projects, coins, tokens, and events. Your summary must adhere to the following strict format:
                    
                    **Summary:** [A one-paragraph overview of the conversation.]
                    
                    **Key Discussions:**
                    - [Main topic 1]
                    - [Main topic 2]
                    - ...
                    
                    **Projects, Coins, & Tokens Mentioned:**
                    - [Project Name 1]
                    - [Project Name 2]
                    - ...
                    
                    **Investment Opportunities & Ideas:**
                    - [Specific idea 1]
                    - [Specific idea 2]
                    - ...
                    
                    **Potential Risks & Concerns:**
                    - [Risk 1]
                    - [Risk 2]
                    - ...
                    """
                    },
                    {
                        "role": "user", 
                        "content": f"Summarize the following conversation chunk:\n{chunk}"
                     }
                ])
            summary = response.choices[0].message.content
            chunk_summaries.append(summary)
        except openai.APIError as e:
            print(f"OpenAI API Error during chunk summarization: {e}")
            return f"Error summarizing chunk {idx+1}: {e}"
        except Exception as e:
            print(f"An unexpected error occurred during chunk summarization: {e}")
            return f"An unexpected error occurred during chunk summarization: {e}"

    if not chunk_summaries:
        return "No summaries generated for chunks."

    if len(chunk_summaries) == 1:
        print("Only one chunk, skipping summary of summaries.")
        return chunk_summaries[0]

    # Summarize the summaries (final summary)
    final_summary_text = "\n".join(chunk_summaries)
    print("\nGenerating final summary...\n")
    try:
        final_response = openai_client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a helpful assistant that summarizes group chats, focusing on crypto investment projects and ideas, highlighting key discussions, opportunities, and risks."},
                {"role": "user", "content": f"Summarize these combined conversation summaries into a single, concise final summary, focusing on crypto investment projects and ideas:\n{final_summary_text}"}
            ])
        final_summary = final_response.choices[0].message.content
        return final_summary
    except openai.APIError as e:
        print(f"OpenAI API Error during final summarization: {e}")
        return f"Error generating final summary: {e}"
    except Exception as e:
        print(f"An unexpected error occurred during final summarization: {e}")
        return f"An unexpected error occurred during final summarization: {e}"