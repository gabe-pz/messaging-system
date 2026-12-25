from messaging_system._includes.log_tools import redis_log
from messaging_system.messaging import senders 

def send_reply(system_response: str, id: str, channel: str) -> None:
    #delete pending state
    redis_log.delete_value(f"pending_state_{id}")
    
    #tiny guard 
    if(system_response == "checker_restricted"):
        print(f"ERROR: passed in checker_restricted for system_response. SKIPPING")
        return None

    if(channel == "ig"):
        senders.send_meta_message(id, system_response, "ig")
        redis_log.redis_write_msg(f"system_response_{id}", system_response)

    elif(channel == "blooio"):
        senders.send_blooio_message(id, system_response)
        redis_log.redis_write_msg(f"system_response_{id}", system_response)

    elif(channel == "messenger"):
        senders.send_meta_message(id, system_response, "messenger")
        redis_log.redis_write_msg(f"system_response_{id}", system_response)

    elif(channel == "test_site"):
        senders.send_test_site(id, system_response)
        redis_log.redis_write_msg(f"system_response_{id}", system_response)

    else: 
        print(f"ERROR: channel {channel} not currently supported!")
        raise

