from messaging_system._includes.log_tools.reddis_log import delete_value
from messaging_system.messaging import senders 

def send_reply(system_response: str, id: str, channel: str) -> None:

    #delete pending state
    delete_value(f"pending_state_{id}")

    if(channel == "ig"):
        senders.send_ig_message(id, system_response)
    elif(channel == "blooio"):
        senders.send_blooio_message(id, system_response)
    elif(channel == "messenger"):
        senders.send_messenger_message(id, system_response)
    else: 
        raise ValueError(f"channel {channel} not supported!")

