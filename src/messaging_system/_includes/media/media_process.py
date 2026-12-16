import os

import requests
from dotenv import load_dotenv
load_dotenv() 

from messaging_system._includes.media import media_process_instructions

#Media processing model
api_url: str = "https://openrouter.ai/api/v1/chat/completions"
api_key = os.getenv("OPENROUTER_API_KEY") 
model_name: str = "z-ai/glm-5.3-flash" 

#function to process media 
def process_media(data_url: str, media_type: str) -> str: 
   
    #prepare info
    media_info: dict = {"url": data_url} 
    media_block: dict = {}
    prompt: str = ""
    
    #determine media type
    if(media_type == "i"):
        prompt = media_process_instructions.image_analyze_system_prompt()

        media_block: dict = {"type": "image_url", "image_url": media_info}


    elif(media_type == "v"):
        prompt = media_process_instructions.video_analyze_system_prompt()

        media_block: dict = {"type": "video_url", "video_url": media_info}

    else:
        raise ValueError("Error: can not processes this type of media")

    #prepare request   
    text_block: dict = {"type": "text", "text": prompt}
    content: list = [text_block, media_block] 
    message: dict = {"role": "user", "content": content} 
    body: dict = {"model": model_name, "messages": [message]}
    headers: dict = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}
    
    #send request to process media
    try:
        http_response: requests.Response = requests.post(api_url, headers=headers, json=body, timeout=120)
        result: dict = http_response.json()
    except (requests.RequestException, ValueError) as error:
        print(f"MEDIA PROCESS ERROR: {error}")
        raise
    
    #response check
    if("choices" not in result):
        print(result)
        raise ValueError("Error: can not processes this type of media")
    
    #media description
    description: str = result["choices"][0]["message"]["content"]

    return description

