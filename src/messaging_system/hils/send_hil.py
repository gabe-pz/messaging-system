from messaging_system.messaging.username import username

from dotenv import load_dotenv
import requests, os

load_dotenv() 

def hil_send_textbelt(hil_reason: str, channel: str, id: str, message_url: str="") -> None:
    #textbelt hils
    textbelt_api_key = os.getenv("TEXTBELT_API_KEY")
    textbelt_api_base_url = "https://textbelt.com/text"
    hil_recpient_number = os.getenv("HIL_RECPIENT_NUMBER")
   
    user_name: str = username(id, channel)
    hil_message: str = f"HIL on user: {user_name}\nChannel: {channel}\nReason: {hil_reason}\nMessage them here: {message_url}"

    data: dict = {
            "phone" : hil_recpient_number, 
            "message" : hil_message,
            "key" : textbelt_api_key
    }

    response = requests.post(textbelt_api_base_url, data)
    response.raise_for_status()

def hil_send_discord(hil_reason: str, id: str, channel: str = "", message_url: str ="") -> None:
    #webhook for discord hils
    hil_webhook = os.getenv("HIL_CHANNEL_WEBHOOK", "").strip()
    user_name: str = username(id, channel)

    text: str = f"**HIL on user**: {user_name}\n**Channel**: {channel}\n**Reason**: {hil_reason}\n**Message them here**: {message_url}"

    #parse empty means a customer typing @everyone never rings the whole server
    payload: dict = {"content": text, "allowed_mentions": {"parse": []}}

    response = requests.post(hil_webhook, json=payload, timeout=20)
    response.raise_for_status()

    
def dev_send_discord(hil_reason: str, id: str, channel: str = "", message_url: str ="") -> None:
    #webhook for discord hils
    hil_webhook = os.getenv("DEV_SEND_CHANNEL_WEBHOOK", "").strip()

    user_name: str = username(id, channel)

    text: str = f"**HIL on user**: {user_name}\n**Channel**: {channel}\n**Reason**: {hil_reason}\n**Message them here**: {message_url}"

    #parse empty means a customer typing @everyone never rings the whole server
    payload: dict = {"content": text, "allowed_mentions": {"parse": []}}

    response = requests.post(hil_webhook, json=payload, timeout=20)
    response.raise_for_status()

    
