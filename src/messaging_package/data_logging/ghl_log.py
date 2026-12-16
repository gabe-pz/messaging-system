from datetime import datetime, timezone
from dotenv import load_dotenv
import requests, os

load_dotenv()
GHL_PROVIDER_ID: str | None = os.getenv("GHL_PROVIDER_ID") 
GHL_APP_TOKEN: str | None = os.getenv("GHL_APP_TOKEN")
GHL_API_KEY: str | None = os.getenv("GHL_API_KEY")
GHL_LOCATION_ID: str | None = os.getenv("GHL_LOCATION_ID")

GHL_BASE_URL: str = "https://services.leadconnectorhq.com"

CONVERSATIONS_VERSION: str = "2021-04-15"
REQUEST_TIMEOUT: int = 10

def ghl_contact_is(id: str) -> str:
    headers: dict[str, str] = {"Authorization": f"Bearer {GHL_API_KEY}", "Version": "2021-07-28", "Accept": "application/json"}
    body = {"locationId": GHL_LOCATION_ID, "phone": id}

    response = requests.post(f"{GHL_BASE_URL}/contacts/upsert", headers=headers, json=body, timeout=15)

    #error check
    try:
        response.raise_for_status()
        return response.json()["contact"]["id"]

    except requests.exceptions.HTTPError as error:
        print(f"GHL HTTP ERROR: {error}")
        raise

def log_to_ghl(contact_id: str, user_text: str, direction: str, sent_time: float, attachments: list[str] = []) -> None:
    
    #formulate message
    message: dict = {"type": "Custom", "conversationProviderId": GHL_PROVIDER_ID, 
                     "contactId": contact_id, "message": user_text, "direction": direction, 
                     "date": datetime.fromtimestamp(sent_time, timezone.utc).isoformat()
    }
    #check attachments
    if(attachments != []):
        message["attachments"] = attachments
    
    #send request
    headers: dict[str, str] = {"Authorization": f"Bearer {GHL_APP_TOKEN}", 
                               "Version": CONVERSATIONS_VERSION, 
                               "Accept": "application/json"
    }
    response = requests.post(f"{GHL_BASE_URL}/conversations/messages/inbound", 
                             headers=headers, json=message, 
                             timeout=REQUEST_TIMEOUT)
    
    #error check
    try:
        response.raise_for_status()

    except requests.exceptions.HTTPError as error:
        print(f"GHL HTTP ERROR: {error}")
        raise
    

