def c_s_pic_check_instructions() -> str:

    return """ 
    # Instructions:

    The state holds the users current message and the message history. The system has already asked the user for a
    picture, in order to quote the custom service they asked about.

    # Question:

    Does the users current message contain a picture or video of what they want quoted?

    # Rules:

    - Judge the current message only, use the message history just to understand what they want quoted
    - The media itself must be there, talking about a picture or promising to send one does not count
    """


def c_s_pic_check_criteria() -> dict[str, str]:

    criteria: dict = {
        "true": """The users current message contains a picture or video, and it corresponds to what they want 
                        quoted""",
        "false": """The users current message contains NO picture or video, or the one it contains does NOT 
                        correspond to what they want quoted""",
    }

    return criteria
