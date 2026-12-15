from upstash_redis.client import Pipeline
from upstash_redis import Redis

from src.includes.logging.summarize.summarize_history import summarize

import json

redis_client: Redis = Redis.from_env() 


#read function for message history
def reddis_read_msg(key: str) -> list:
    values_as_text: list[str] = redis_client.lrange(key, 0, -1)
    values: list = []

    for value_as_text in values_as_text:
        try:
            #append dict if dict, else append it as str
            value: dict = json.loads(value_as_text)
            values.append(value)
        except json.JSONDecodeError:
            values.append(value_as_text)

    return values

#write for message history
def reddis_write_msg(key: str, value) -> None:
    max_entries: int = 10

    #summarize convo, if outside limits
    if(key.endswith("_system_response") and redis_client.llen(key) >= 10):
        id: str = key.removesuffix("_system_response")
        summarize(id)


    if(isinstance(value, dict)):
        value_as_text: str = json.dumps(value, ensure_ascii=False) 
        redis_client.rpush(key, value_as_text) 

    else:
        redis_client.rpush(key, value) 

