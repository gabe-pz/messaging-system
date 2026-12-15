
from src.includes.logging.summarize.summarize_instructions import summary_prompt
from src.includes.state_form.message_form import message_history_form

from upstash_redis import Redis

import includes.language_models.model_calls as mc
import includes.logging.reddis_log as reddis_log
import json

redis_client: Redis = Redis.from_env() 

#PARAMETERS 
max_tokens: int = 18000 
effort_level: str = "medium"

#summarize for message history length exceeding max lenght
def summarize(id: str) -> None: 
    conversation_history: dict | None = message_history_form(id)      
    conversation_summary_key: str = f"previous_conversation_summary_{id}"

    #*****SUMMARIZE CONVERSATION*****
    conversation_history_as_text: str = json.dumps(conversation_history)
    summary_message: str = f"CURRENT CONVERSATION TO SUMMARIZE:\n{conversation_history_as_text}"
    current_convo_summary: str = mc.llm_call(summary_prompt(), summary_message, max_tokens, effort_level)

    #*****WRITE THE SUMMARY****** 
    reddis_log.write_value(conversation_summary_key, current_convo_summary)        
 
    print(f"SUMMARIZED CONVERSATION WITH {id}")


