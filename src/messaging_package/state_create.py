#helper includes
from src.includes.state_form import message_form as mf
from src.includes.logging import reddis_log as reddis_log

#standard imports 
from datetime import datetime
from zoneinfo import ZoneInfo
from json import load


def user_message_create(message_batch: list, channel: str, id: str) -> dict: 
    #******FORMULATE USER MESSAGE*****
    try:
        user_message: dict = mf.message_form(message_batch, channel)

    except Exception as error:
        print(f"user_message_{id} formulation error: {error}")

        #trigger a paused_hil
        

    return  user_message


def message_history_create(user_message: dict, id: str) -> dict:
    #*****ASSEMBLE THE MESSAGE HISTORY*****
    message_history: dict = {}
    try:
        message_history = mf.message_history_form(id) 

    #without history message can stil be answered on its own
    except Exception as error:
        print(f"Message history error: {error}")

    #*****WRITE THE USER MESSAGE*****
    try:
        reddis_log.reddis_write(f"{id}_user_msg", user_message)

    except Exception as error:
        print(f"Write error: {error}")

    return message_history

def state_create(message_batch: list, channel: str, id: str, shop_info: dict) -> dict:
    shop_name = shop_info.get("shop_name")
    shop_time_zone = shop_info.get("shop_time_zone") 

    if(shop_name is None):
        raise ValueError("ERROR: shop_name can not be none, fill it in or check spelling") 
        return {}
    if(shop_time_zone is None):
        raise ValueError("ERROR: shop_time_zone can not be none, fill it in or check spelling")
        return {}


    #create shop time 
    shop_time: datetime = datetime.now(ZoneInfo(shop_time_zone)) 
    current_date_time: str = shop_time.strftime("%A, %B %d, %Y at %I:%M %p")    

    #create state
    user_message: dict = user_message_create(message_batch, channel, id)
    message_history: dict =  message_history_create(user)
    state: dict = {"current_date_time": current_date_time, "current_user_message": user_message, "message_history": message_history}
    
    return state
