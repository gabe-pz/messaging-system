from messaging_system._includes.log_tools.summarize.summarize_history import summarize

from upstash_redis import Redis
import json

redis_client: Redis = Redis.from_env() 


#read function for message history
def redis_read_msg(key: str) -> list[str]:
    values: list[str] = []
    
    try:
        #read all the values with particular key, in order to values list
        values = redis_client.lrange(key, 0, -1)
    except Exception as error:
        print(f"Error with reading {key} messages of {error}")
        raise 
    
    return values

#write for message history
def redis_write_msg(key: str, value) -> None:

    value_as_text: str = json.dumps(value, ensure_ascii=False) 
    redis_client.rpush(key, value_as_text) 

    #summarize convo, if outside limits, after the write so the newest reply makes it in the summary
    if(key.startswith("system_response") and redis_client.llen(key) > 12):
        id: str = key.removeprefix("system_response_")
        summarize(id)

#read genric value 
def read_value(key: str):

    try:
        value = redis_client.get(key)
        return value

    except Exception as error:
        print(f"Error {error} with reading value for key {key}")
        raise

#write generic value
def write_value(key: str, value) -> None:
    write_val: str = json.dumps(value)
    
    try:
        result = redis_client.set(key, write_val) 
    except Exception as error: 
        print(f"Write value {value} for key {key} Error: {error}")
        raise

def delete_value(key: str) -> None:

    try:
        redis_client.delete(key)
    except Exception as error: 
        print(f"Deleting key {key} error: {error}")
        raise




