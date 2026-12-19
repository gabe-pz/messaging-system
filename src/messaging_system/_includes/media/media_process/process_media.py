from logging import ERROR

import requests,os
from dotenv import load_dotenv
from requests.api import request
load_dotenv() 

from messaging_system._includes.media.media_process import processing_media_prompts

#Media processing model
MEDIA_PROCESS_MODEL_BASE_URL: str = "https://openrouter.ai/api/v1/chat/completions"
API_KEY= os.getenv("OPENROUTER_API_KEY") 
MEDIA_PROCESS_MODEL: str = "z-ai/glm-5.3-flash" 

#function to process media 
def process_media(data_url: str, media_type: str) -> str: 
   
    #prepare info
    media_info: dict = {"url": data_url} 
    media_block: dict = {}
    process_prompt: str = ""
    
    #determine media type
    if(media_type == "i"):
        process_prompt = processing_media_prompts.image_analyze_system_prompt()

        media_block: dict = {"type": "image_url", "image_url": media_info}


    elif(media_type == "v"):
        process_prompt = processing_media_prompts.video_analyze_system_prompt()

        media_block: dict = {"type": "video_url", "video_url": media_info}

    else:
        raise ValueError("PROCESSING ERROR: can not processes this type of media")

    #prepare request   
    text_block: dict = {"type": "text", "text": process_prompt}
    content: list = [text_block, media_block] 

    message: dict = {"role": "user", "content": content} 
    body: dict = {"model": MEDIA_PROCESS_MODEL, "messages": [message]}
    headers: dict = {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}
    
    #send request
    http_response: requests.Response = requests.post(MEDIA_PROCESS_MODEL_BASE_URL, headers=headers, json=body, timeout=120)

    try:
        result: dict = http_response.json()
    except requests.exceptions.HTTPError as error: 
        print(f"HTTP error: {error}")
        raise

    #check the response 
    if("choices" not in result):
        print(f"Error choices not in {result}")
        raise 
    
    #media description
    description: str = result["choices"][0]["message"]["content"]

    return description
