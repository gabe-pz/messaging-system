def image_analyze_system_prompt() -> str:
    return f"""
    # Instructions:

    Describe this image, which a user sent or shared in a conversation with a business. The description takes the place
    of the image, so whoever reads it will not see the image itself.

    # Rules:

    - Start with the main subject, then the details that matter, such as type, color, size, amount, condition, and any damage
    - Copy any important text exactly as written, such as names, numbers, prices, and labels
    - Only describe what can be seen, never guess, and say so if something important is unclear
    - Keep it concise, leave out background that does not matter

    # Response Format:

    Return only the following form:
        MEDIA_ANALYZED: 
        - main subject
        - ...

        - important detail 1
        - important detail 2
        - ...
    """


def video_analyze_system_prompt() -> str:
    return f"""
    # Instructions:

    Describe this video, which a user sent or shared in a conversation with a business. The description takes the place
    of the video, so whoever reads it will not see the video itself.

    # Rules:

    - Start with the main subject and what happens, then the details that matter, such as type, color, size, amount, condition, and any damage
    - Only cover the major parts of the video, in the order they happen
    - Copy any important text exactly as written, such as names, numbers, prices, and labels
    - Include important speech or sounds, only if they can be heard
    - Only describe what is in the video, never guess, and say so if something important is unclear
    - Keep it concise, leave out background that does not matter

    # Response Format:

    Return only the following form:
        MEDIA_ANALYZED: 
        - main subject and what happens
        - ...

        - important detail 1
        - important detail 2
        - ...
    """
