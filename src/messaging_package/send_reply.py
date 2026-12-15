from src.messaging_package.messaging import senders as send

def send_reply(system_response: str, id: str, channel: str) -> None:
    #*****SEND RESPONSE*****
    if(system_response != ""): 
        if(channel == "ig"):
            send.send_ig_message(id, system_response)
        elif(channel == "blooio"):
            send.send_blooio_message(id, system_response)
        elif(channel == "messenger"):
            send.send_messenger_message(id, system_response)
        else: 
            raise ValueError(f"channel {channel} not supported!")

    else:
        raise ValueError("system_response can not be empty")
