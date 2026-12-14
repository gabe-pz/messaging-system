from dotenv import load_dotenv

import requests, os


load_dotenv() 
textbelt_api_key = os.getenv("TEXTBELT_API_KEY")
textbelt_api_base_url = "https://textbelt.com/text"


def hil_send(hil_reason: str, channel: str, id: str) -> None:
    hil_recpient = os.getenv("hil_recpient")
   
    hil_message: str = f"HIL on user: NAME\nChannel: {channel}\nMessage them here: URL\nHIL_REASON: {hil_reason}"

    data: dict = {
            "phone" : hil_recpient, 
            "message" : hil_message,
            "key" : textbelt_api_key
    }

    response = requests.post(textbelt_api_base_url, data)
    response.raise_for_status()
    
