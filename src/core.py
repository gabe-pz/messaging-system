#helper includes
from includes.state_form import message_form as mf
from includes.logging import reddis_log as reddis_log
from includes.messaging import senders as send

#standard imports 
from datetime import datetime
from zoneinfo import ZoneInfo
from json import load

#main routing 
from src import route

def state_create(message_batch: list, channel: str, id: str, shop_time: str) -> dict:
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
    shop_time: datetime = datetime.now(ZoneInfo(shop_time))

    current_date_time: str = shop_time.strftime("%A, %B %d, %Y at %I:%M %p")
    
    state: dict = {"current_date_time": current_date_time, "current_user_message": user_message, "message_history": message_history}
    
    return state

def route_state(state: dict, id: str, channel: str) -> tuple:

    #one retry so a timed out or busy model still gets a real reply out
    try:
        system_response: str = route.route_main(state, id, channel)

    except Exception as error:
        print("RETRYING")
        system_response: str = route.route_main(state, id, channel)

    #*****WRITE SYSTEM RESPONSE*****
    try:
        reddis_log.reddis_write(f"{id}_system_response", system_response)

    except Exception as error:
        print(f"Write error: {error}")

    return (system_response, "other info")

def send_reply(system_response: str, id: str, channel: str) -> None:
    #*****SEND RESPONSE*****
    if(system_response != ""): 
        if(channel == "ig"):
            send.send_ig_message(id, system_response)
        elif(channel == "blooio"):
            send.send_blooio_message(id, system_response)
        elif(channel == "messenger"):
            send.send_messenger_message(id, system_response)

        print(f"SYSTEM SENT: {system_response}")
        print()

    else:
        print("System response empty error")
def log_reply(state: dict, system_response: str, channel:str, id: str, user_info: str, shop_info: str, log_platforms: list):
    #log to platforms for particular user
    pass


#core function that handles formulates the state, runs state check, then routes and responds to message
def core(current_message_batch: list, id: str, channel: str) -> None:
    
    #state
    state: dict = state_create(current_message_batch, channel, id, "America/Chicago")
    
    #route state for system reply
    system_reply: str = route_state(state, id, channel)[0]
    
    #send reply
    send_reply(system_reply, id, channel)

    #log reply(need to do)
    #log_reply()

   
    
   

