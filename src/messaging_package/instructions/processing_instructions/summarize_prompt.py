

def summary_prompt() -> str: 
    return """
    Summarize this text conversation between the system for a car customization shop, and one customer, so the shop's systme can keep going without the full history.

    The input is JSON like string, oldest first: user_message_N is the customer and system_response_to_user_message_N is the shop's reply to it. 
    A conversation_summary entry already covers even earlier messages, merge it in.

    Write one short plain text paragraph, under 120 words, that keeps:
    - the customer's vehicle (year, make, model) exactly as they typed it
    - every service discussed and every price the shop quoted, with the exact numbers written like the shop does (299$, not $299)
    - what the customer decided, asked for, or is still waiting on (booking, the shop checking on something, a hand off to the owner)
    - what any media they sent or replied to showed, if it matters

    Only use facts from the conversation. No greeting, no advice, no markdown, no em dashes.
"""
