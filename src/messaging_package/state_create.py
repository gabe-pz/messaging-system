#helper includes
from src.includes.state_form import message_form as mf
from src.includes.logging import reddis_log as reddis_log

#standard imports 
from datetime import datetime
from zoneinfo import ZoneInfo
from json import load

def state_create(message_batch: list, channel: str, id: str, shoptime: str) -> dict:
    #******FORMULATE USER MESSAGE*****
    try:
        user_message: dict = mf.message_form(message_batch, channel)

    #media that breaks is dropped from user_message 
    except Exception as error:
        print(f"Message formulation error: {error}")
        
        #create user message with only the text, such that still get response
        text_batch: list = []
        for message in message_batch:
            if(isinstance(message, str)):
                text_batch.append(message)
        user_message = mf.message_form(text_batch, channel)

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

    
    #*****CREATE THE STATE*****
    #determine the shop time
    shop_time: datetime = datetime.now(ZoneInfo(shoptime))

    current_date_time: str = shop_time.strftime("%A, %B %d, %Y at %I:%M %p")
    
    state: dict = {"current_date_time": current_date_time, "current_user_message": user_message, "message_history": message_history}
    
    return state
