from messaging_system._includes.media.media_prep import prepare_media
from messaging_system._includes.media.media_process import process_media

from messaging_system._includes.state_form.media_form import media_element_form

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
def message_history_form(id: str) -> dict | None:
    from messaging_system._includes.log_tools.reddis_log import read_value, reddis_read_msg

    conversation_summary: str | None = read_value(f"previous_conversation_summary_{id}")
    user_messages: list[str] = reddis_read_msg(f"user_message_{id}") 
    system_responses: list[str] = reddis_read_msg(f"system_response_{id}]") 
    

    user_messages_len: int = len(user_messages)
    system_responses_len: int = len(system_responses)
    
    conversation_history: dict = {}

    try: 
        if(conversation_summary is not None):

            conversation_history[f"previous_conversation_summary"] = conversation_summary

            if(system_responses_len > user_messages_len):
                for i in range(system_responses_len):
                    conversation_history[f"user_message_{i}"] = user_messages[i]
                    conversation_history[f"system_response_{i}"] = system_responses[i]
            else:
                for i in range(user_messages_len):
                    conversation_history[f"user_message_{i}"] = user_messages[i]
                    conversation_history[f"system_response_{i}"] = system_responses[i]
        else:
            if(system_responses_len > user_messages_len):
                for i in range(system_responses_len):
                    conversation_history[f"user_message_{i}"] = user_messages[i]
                    conversation_history[f"system_response_{i}"] = system_responses[i]
            else:
                for i in range(user_messages_len):
                    conversation_history[f"user_message_{i}"] = user_messages[i]
                    conversation_history[f"system_response_{i}"] = system_responses[i]


        return conversation_history

    except Exception as error: 
        print(f"Error forming the message history: {error}")
        raise



