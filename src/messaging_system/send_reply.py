from messaging_system._includes.log_tools import reddis_log
from messaging_system.messaging import senders 

def send_reply(system_response: str, id: str, channel: str) -> None:

    #delete pending state
    reddis_log.delete_value(f"pending_state_{id}")

    if(channel == "ig"):
        senders.send_meta_message(id, system_response, "ig")
        reddis_log.reddis_write_msg(f"system_response_{id}", system_response)

    elif(channel == "blooio"):
        senders.send_blooio_message(id, system_response)
        reddis_log.reddis_write_msg(f"system_response_{id}", system_response)

    elif(channel == "messenger"):
        senders.send_meta_message(id, system_response, "messenger")
        reddis_log.reddis_write_msg(f"system_response_{id}", system_response)

    elif(channel == "test_site"):
        senders.send_test_site(id, system_response)
        reddis_log.reddis_write_msg(f"system_response_{id}", system_response)

    else: 
        print(f"ERROR: channel {channel} not currently supported!")
        raise

