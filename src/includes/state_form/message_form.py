from src.includes.media.media_prep import prepare_media
from src.includes.media.media_process import process_media
from src.includes.logging.reddis_log import reddis_read_msg


from includes.state_form.media_form import media_element_form

#function that forms the message in the state
def message_form(current_message_batch: list, channel: str) -> dict:
    current_attatchments: list = []
    current_referrals: list = []
    current_text: list = []

    #extract content from message batch
    for message in current_message_batch:
        if(isinstance(message, list) and message != []):
            current_attatchments.append(message)
        
        elif(isinstance(message, str)):
            current_text.append(message) 

        elif(isinstance(message, dict) and message != {}):
            current_referrals.append(message)

    media: dict = {}
    if(current_attatchments != [] or current_referrals != []):
        media_elements: list[dict] = media_element_form(current_attatchments, current_referrals, channel)

        for i, media_element in enumerate(media_elements):
            media[f"media_element_{i}"] = media_element

    text: str = "" 
    if(current_text != []):
        for txt in current_text:
            text += f"{txt} "

    message: dict = {
            "user_media": media, 
            "user_text": text
    }

    return message

#function that forms the message history in state
def message_history_form(id: str):
    user_messages: list[str] = reddis_read_msg(f"user_msg_{id}") 
    system_responses: list[str] = reddis_read_msg(f"system_res_{id}]") 

    msg_hist: dict = {} 

    if(len(user_messages) == len(system_responses)):
        for i in range(len(user_messages)):
            msg_hist[f"user_message_{i}"] = user_messages[i]
            msg_hist[f"system_response_to_user_message_{i}"] = system_responses[i]

    else:
        if(len(user_messages) > len(system_responses)):
           for i in range(len(user_messages)):
               if(i < len(system_responses)):
                    msg_hist[f"user_message_{i}"] = user_messages[i]
                    msg_hist[f"system_response_to_user_message_{i}"] = system_responses[i]
               else:
                    msg_hist[f"user_message_{i}"] = user_messages[i]
        else: 
           for i in range(len(system_responses)):
               if(i < len(user_messages)):
                    msg_hist[f"user_message_{i}"] = user_messages[i]
                    msg_hist[f"system_response_to_user_message_{i}"] = system_responses[i]

               else:
                    msg_hist[f"system_response_to_user_message_{i}"] = system_responses[i]


    return msg_hist

