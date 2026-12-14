from dotenv import load_dotenv

from src.messaging_package.instructions.processing_instructions import media_process_prompts
import os, requests


load_dotenv() 

#API init for model call
api_url: str = "https://openrouter.ai/api/v1/chat/completions"
api_key: str = os.getenv("OPENROUTER_API_KEY") or ""
model_name: str = "z-ai/glm-5.3-flash" 

#function to process media 
def process_media(data_url: str, media_type: str) -> str: 
    
    media_info: dict = {"url": data_url} 

    media_block: dict = {}

    prompt: str = ""

    if(media_type == "i"):
        prompt = media_process_prompts.image_analyze_system_prompt()

        media_block: dict = {"type": "image_url", "image_url": media_info}


    elif(media_type == "v"):
        prompt = media_process_prompts.video_analyze_system_prompt()

        media_block: dict = {"type": "video_url", "video_url": media_info}

    else:
        return "ERROR: MEDIA COULT NOT BE PROCESSED"

    text_block: dict = {"type": "text", "text": prompt}

    content: list = [text_block, media_block] 

    message: dict = {"role": "user", "content": content} 

    body: dict = {"model": model_name, "messages": [message]}

    headers: dict = {"Authorization": f"Bearer {api_key}", "Content-Type": "application/json"}

    try:
        http_response: requests.Response = requests.post(api_url, headers=headers, json=body, timeout=120)
        result: dict = http_response.json()
    except (requests.RequestException, ValueError) as error:
        print("MEDIA PROCESS ERROR: " + str(error))
        return "ERROR: MEDIA COULT NOT BE PROCESSED"

    if("choices" not in result):
        print(result)
        return "ERROR: MEDIA COULT NOT BE PROCESSED"

    description: str = result["choices"][0]["message"]["content"]

    return description

