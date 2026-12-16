from urllib.parse import quote
import requests, os, time

BLOOIO_API_KEY = os.getenv("BLOOIO_API_KEY")
IG_ACCESS_TOKEN = os.getenv("IG_ACCESS_TOKEN")
MESSENGER_ACCESS_TOKEN = os.getenv("MESSENGER_ACCESS_TOKEN")

#BASE SEND URLS
BLOOIO_BASE_URL = "https://backend.blooio.com/v2/api"
IG_SEND_URL = "https://graph.instagram.com/v25.0/me/messages"
MESSENGER_SEND_URL = "https://graph.facebook.com/v25.0/me/messages"

#sender function for instagram
def send_ig_message(recipient_id: str, text: str) -> bool:
    try:
        res = requests.post(
            IG_SEND_URL,
            headers={"Authorization": f"Bearer {IG_ACCESS_TOKEN}", "Content-Type": "application/json"},
            json={"recipient": {"id": recipient_id}, "message": {"text": text}},
            timeout=20,
        )
        if res.status_code >= 400:
            print(f"[IG] send to {recipient_id} failed {res.status_code}: {res.text[:300]}")
            return False
        return True
    except Exception as e:
        print(f"[IG] send to {recipient_id} errored: {e}")
        return False

#sender function for messenger
def send_messenger_message(recipient_id: str, text: str) -> bool:
    try:
        res = requests.post(
            MESSENGER_SEND_URL,
            headers={"Authorization": f"Bearer {MESSENGER_ACCESS_TOKEN}", "Content-Type": "application/json"},
            json={"recipient": {"id": recipient_id}, "messaging_type": "RESPONSE", "message": {"text": text}},
            timeout=20,
        )
        if res.status_code >= 400:
            print(f"[MESSENGER] send to {recipient_id} failed {res.status_code}: {res.text[:300]}")
            return False
        return True
    except Exception as e:
        print(f"[MESSENGER] send to {recipient_id} errored: {e}")
        return False

#sender function for blooio
def send_blooio_message(recipient: str, text: str) -> bool:
    try:
        res = requests.post(
            f"{BLOOIO_BASE_URL}/chats/{quote(recipient, safe='')}/messages",
            headers={"Authorization": f"Bearer {BLOOIO_API_KEY}", "Content-Type": "application/json"},
            json={"text": text},
            timeout=20,
        )
        if res.status_code >= 400:
            print(f"[BLOOIO] send to {recipient} failed {res.status_code}: {res.text[:300]}")
            return False
        return True
    except Exception as e:
        print(f"[BLOOIO] send to {recipient} errored: {e}")
        return False

#*****TYPING FUNCTIONS*****
def typing_effect(channel: str, recipient: str) -> None: 
    if(channel == "blooio"):
        typing_url: str = f"{BLOOIO_BASE_URL}/chats/{quote(recipient, safe='')}/typing"
        headers: dict[str, str] = {"Authorization": f"Bearer {BLOOIO_API_KEY}"}
    elif(channel == "ig"):
        headers: dict[str, str] = {"Authorization": f"Bearer {IG_ACCESS_TOKEN}", "Content-Type": "application/json"}
        payload: dict = {"recipient": {"id": recipient}, "sender_action": "typing_on"}
    elif(channel == "messenger"):
        headers: dict[str, str] = {"Authorization": f"Bearer {MESSENGER_ACCESS_TOKEN}", "Content-Type": "application/json"}
        payload: dict = {"recipient": {"id": recipient}, "sender_action": "typing_on"}
    else: 
        raise ValueError(f"Channel {channel} not supported for typing effects")
    
    #effects
    time.sleep(5)
    requests.post(typing_url, headers=headers, timeout=10)
    
    time.sleep(7)
    requests.delete(typing_url, headers=headers, timeout=10)

