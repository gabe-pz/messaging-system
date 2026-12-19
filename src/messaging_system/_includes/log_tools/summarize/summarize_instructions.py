
def summary_prompt() -> str: 
    return """
    # Prompt 

    - Take the back and forth conversation, and summarize the KEY points of the conversation 
    - Your summary should be concise, yet still keep all MAJOR information within it, such as services talked about, prices, anything specfic to the user that can identify them
    """
