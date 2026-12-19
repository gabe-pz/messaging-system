#helper includes
from messaging_system._includes.state_form import message_form 
from messaging_system._includes.log_tools import reddis_log 

#standard imports 
from datetime import datetime
from zoneinfo import ZoneInfo
from json import load


def user_message_create(message_batch: list, channel: str, id: str) -> dict | None: 
    #******FORMULATE USER MESSAGE*****
    try:
        user_message: dict = message_form.message_form(message_batch, channel)
        return user_message

    except Exception as error:
        print(f"user_message_{id} formulation error: {error}")
        raise

    #*****WRITE USER MESSAGE******
    reddis_log.reddis_write_msg(key, user_message)
        


def state_create(message_batch: list, channel: str, id: str, business_tz: str) -> dict:
    """
    1. message_batch is a list that can have elements of:
        - strings that are user text j
        - lists of dicts that are attachments
        - dicts that are refferals for meta channels
    2. channels are: 
        - "blooio" for blooio
        - "ig" for instagram
        - "messenger" for messenger
        - "testing_site" for the testing website
    3. business_tz is the time zone for business: 
        - format should be of that such that accepted by ZoneInfo function from zone info lib
    """
    #create shop time 
    shop_time: datetime = datetime.now(ZoneInfo(business_tz)) 
    current_date_time: str = shop_time.strftime("%A, %B %d, %Y at %I:%M %p")    

    #create state
    message_history: dict | None =  message_form.message_history_form(id)
    user_message: dict | None = user_message_create(message_batch, channel, id)
    state: dict = {"current_date_time": current_date_time, "current_user_message": user_message, "message_history": message_history}

    #write the state as pending
    reddis_log.write_value(f"pending_state_{id}", state)
    
    return state
