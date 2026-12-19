
def image_analyze_system_prompt() -> str: 
    return f"""

    # PROMPT 
    - Return a structured detailed description of the media. Keep it concise and emphaize only the important sections 
    
    # Response Format
    The response should be very structured, with the following form: 
        MEDIA_ANALYZED: 
        - main parts 
        - ...

        - sub part 1
        - sub part 2

    """

def video_analyze_system_prompt() -> str:
    return f"""

    # PROMPT 
    - Return a structured detailed description of the media. Keep it concise and emphaize only the important sections 
    - Only the major sections of the video.

    # Response Format
    The response should be very structured, with the following form: 
        MEDIA_ANALYZED: 
        - main parts 
        - ...

        - sub part 1
        - sub part 2

    """

