


def c_s_pic_check_instructions() -> str:

    return """ 
    # Instructions:

    For the users current state, as defined in state. Has the user, responded with a picture, for the systems ask for 
    a picture in order to quote their custom service they have asked about?
    """
def c_s_pic_check_criteria() -> dict[str, str]: 

    criteria: dict = {
            "true": """The current users message contains a media element, of a picture or video, that corresponds to 
                        what they want a custom quote on""",
            "false": """The current users message does NOT contain a media element that corresponds to what they are 
                        wanting a custom quote of"""

    }

    return criteria
