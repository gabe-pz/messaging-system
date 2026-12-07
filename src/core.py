from json import load

from helpers.state_form import message_form, message_history_form
from helpers.log import write, write_bs, read_bs, has_id, RESTRICTED_KEY
from helpers import senders as send

from src import mams
from src.rage_functions import restricted_analyzer

from datetime import datetime
from zoneinfo import ZoneInfo


#core function that handles formulates the state, runs state check, then routes and responds to message
def core(current_message_batch: list, id: str, channel: str) -> None:
    
    #******FORMULATE USER MESSAGE*****
    try:
        user_message: dict = message_form(current_message_batch, channel)

    #media that breaks is dropped from user_message for now...
    except Exception as error:
        print(f"MESSAGE FORM ERROR: {error})
        
        #create user message with only the text, such that still get response
        text_batch: list = []
        for message in current_message_batch:
            if(isinstance(message, str)):
                text_batch.append(message)
        user_message = message_form(text_batch, channel)

    #*****ASSEMBLE THE MESSAGE HISTORY*****
    message_history: dict = {}
    try:
        message_history = message_history_form(id) 

    #without history message can stil be answered on its own
    except Exception as error:
        print(f"Message history error: {error}")


    #*****WRITE THE USER MESSAGE*****
    try:
        write(f"{id}_usermsg", user_message)

    except Exception as error:
        print(f"Write error: {error}")

    
    #*****CREATE THE STATE*****
    #determine the shop time
    shop_time: datetime = datetime.now(ZoneInfo("America/Chicago"))

    current_date_time: str = shop_time.strftime("%A, %B %d, %Y at %I:%M %p")

    state: dict = {"current_date_time": current_date_time, "current_user_message": user_message, "message_history": message_history}#formulate state

    
    #system response
    system_response: str = ""
    try: 
        #******STATE CHECK****** 
        restricted: bool = has_id(RESTRICTED_KEY, id)
        if(restricted):
            print(f"RESTRICTED: {id}")

            #jev decides if the message is a service or booking question the system can answer, anything else stays ignored
            restricted_result: str = restricted_analyzer(state)

            print(f"RESTRICTED RESULT: {restricted_result}")
            print()

            #answered straight from the branch so the customer stays restricted and skips mams
            if(restricted_result == "service_and_pricing"):
                system_response = m.service_and_pricing_branch(state, id)

            elif(restricted_result == "booking"):
                system_response = m.booking_branch(state, id)

        else:

            #one retry so a timed out or busy model still gets a real reply out
            try:
                agent_response = m.mams(state, id, channel)

            except Exception as error:
                print(f"Error with MAMS: {error}")
                print("RETRYING")

                agent_response = m.mams(state, id, channel)


        #pricing check
        if("$" in agent_response):
            write_bs(f"{id}_bstate", {"pricing_state": "SENT"}) 


    except Exception as error:
        print("CORE ERROR: " + str(error))

    
    #SEND RESPONSE FOR PARICULAR CHANNEL 
    if(agent_response != ""): 
        if(channel == "ig"):
            send.send_ig_message(id, agent_response)
        elif(channel == "blooio"):
            send.send_blooio_message(id, agent_response)
        elif(channel == "messenger"):
            send.send_messenger_message(id, agent_response)

        print(f"AGENT SENT: {agent_response}")
        print()

    #WRITE AGENT RESPONSE 
    try:
        write(f"{id}_agentres", agent_response)

    except Exception as error:
        print("WRITE ERROR: " + str(error))

