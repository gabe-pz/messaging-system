from messaging_system._includes.state_form import media_functions 

#function to form  the media elements in state
def media_element_form(attatchments: list, referrals: list, channel: str) -> list[dict]:  
    if(channel == "blooio"):
        media_elements: list[dict] = media_functions.process_general_media(attatchments)
        return media_elements 
    elif(channel == "ig"):
        media_elements: list[dict] = media_functions.process_instagram_media(attatchments, referrals)
        return media_elements
    elif(channel == "messenger"):
        media_elements: list[dict] = media_functions.process_messenger_media(attatchments, referrals)
        return media_elements
    elif(channel == "incoming_form"): 
        media_elements: list[dict] = media_functions.process_general_media(attatchments)
        return media_elements
    else:
        raise ValueError(f"Error: can not process media on channel {channel}")
