
from messaging_system._includes.log_tools.summarize.summarize_instructions import summary_prompt
from messaging_system._includes.state_form.message_form import message_history_form

from upstash_redis import Redis

import messaging_system._includes.language_models.model_calls as mc
import messaging_system._includes.log_tools.redis_log as redis_log
import json

redis_client: Redis = Redis.from_env() 

#PARAMETERS 
max_tokens: int = 18000 
effort_level: str = "medium"

#summarize for message history length exceeding max lenght
def summarize(id: str) -> None: 
    #get lengths 
    user_messages_len: int = redis_client.llen(f"user_message_{id}") 
    system_responses_len: int = redis_client.llen(f"system_response_{id}")
    conversation_history: dict | None = message_history_form(id)      
    conversation_summary_key: str = f"previous_conversation_summary_{id}"

    #*****SUMMARIZE CONVERSATION*****
    conversation_history_as_text: str = json.dumps(conversation_history)
    summary_message: str = f"CURRENT CONVERSATION TO SUMMARIZE:\n{conversation_history_as_text}"
    current_convo_results: tuple = mc.llm_call(summary_prompt(), summary_message, max_tokens, effort_level)
    current_convo_summary: str = current_convo_results[0]


    #*****WRITE THE SUMMARY****** 
    redis_log.write_value(conversation_summary_key, current_convo_summary)        
    print(f"SUMMARIZED CONVERSATION WITH {id}")


    #remove only the messages for everything summarizer will read. Meaning keep only the elements from the current message length, to end of the list, for each list
    #this is done with ltrim, which takes in start(list length) and end as -1, to essentially remove all elements from element at message length, downwards to start of list, by only keeping messages from there to end of list
    #this is done to account for the case user messaged in during summary so do not remove those new messages 
    redis_client.ltrim(f"user_message_{id}", user_messages_len, -1)
    redis_client.ltrim(f"system_response_{id}", system_responses_len, -1)


