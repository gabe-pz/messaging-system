from upstash_redis import Redis
from upstash_redis.client import Pipeline

import includes.language_models.model_calls as mc
import includes.logging.reddis_log as reddis_log

from src.includes.logging.summarize.summarize_instructions import summary_prompt


import json

redis_client: Redis = Redis.from_env() 

#PARAMETERS 
max_tokens: int = 18000 
effort_level: str = "medium"

#summarize for message history length exceeding max lenght
def summarize(id: str) -> None: 
    #******KEY SETUP******
    user_key: str = f"user_msg_{id}"
    system_key: str = f"system_response_{id}"
    

    try:
        user_messages: list = reddis_log.reddis_read(user_key)
        system_responses: list = reddis_log.reddis_read(system_key)
        
        #******SETUP CONVERSATIONS******
        conversation: dict = {} 
        if(len(user_messages) > len(system_responses)):
            for i in range(len(user_messages)):
                conversation[f"user_message_{i}"] = user_messages[i]
                conversation[f"system_response_to_user_message_{i}"] = system_responses[i]


        else:
            for i in range(len(system_responses)):
                conversation[f"user_message_{i}"] = user_messages[i]

                conversation[f"system_response_to_user_message_{i}"] = system_responses[i]

        summary: str = mc.llm_call(summary_prompt(), json.dumps(conversation, ensure_ascii=False), max_tokens, effort_level)

        if(summary is None or summary.strip() == ""):
            raise ValueError("empty summary")


        #******CLEAR KEYS*****
        redis_client.delete(system_key)
        redis_client.delete(user_key)

        #*****Write summary*****
        reddis_log.reddis_write(f"conversation_summary_{id}", summary)
         
    #print error
    except Exception as error:
        raise ValueError(f"SUMMARY ERROR: {error}")    
        
