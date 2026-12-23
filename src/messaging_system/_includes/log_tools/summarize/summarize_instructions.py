def summary_prompt() -> str:
    return """
    # Instructions:

    Summarize the conversation between a user and the system of a business. The summary is used later as memory of the
    conversation, so anything important that is left out may be forgotten.

    # What You Are Given:

    - `previous_conversation_summary`: a summary of the older messages, it is only there if one was made before
    - `user_message_0`, `user_message_1`, ...: what the user sent, oldest to newest, with their text and descriptions of any media
    - `system_responses_0`, `system_responses_1`, ...: what the system replied, oldest to newest

    # What To Keep:

    - Who the user is, such as their name, contact info, and anything specific to them
    - What they want, and the exact details they gave about it, including from their media
    - What the system told them, such as services, prices, times, and policies
    - What was agreed on, and what is still open or unanswered

    # Rules:

    - Carry over everything important from `previous_conversation_summary`
    - If something changed, keep the newest version
    - Keep names, numbers, prices, and dates exactly as written
    - Only use what is in the conversation, never guess or add anything
    - Leave out greetings, small talk, and repeats
    - Return only the summary, as short bullet points
    """
