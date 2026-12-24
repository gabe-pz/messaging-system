from urllib.parse import quote
import requests, os, time


#sender function for instagram
def send_meta_message(recipient_id: str, msg: str, channel: str) -> None:    
    #grab urls and tokens
    IG_SEND_URL: str = os.getenv("IG_SEND_URL")or ""
    MESSENGER_SEND_URL: str = os.getenv("MESSENGER_SEND_URL") or "" 
    IG_ACCESS_TOKEN = os.getenv("IG_ACCESS_TOKEN")
    MESSENGER_ACCESS_TOKEN = os.getenv("MESSENGER_ACCESS_TOKEN")

    #route POST for channel
    if(channel == "ig"):
        #prepare request
        headers: dict[str, str] = {"Authorization": f"Bearer {IG_ACCESS_TOKEN}", "Content-Type": "application/json"}
        payload: dict[str, dict[str, str]] = {"recipient": {"id": recipient_id}, "message": {"text": msg}}

        response = requests.post(IG_SEND_URL,headers=headers, json=payload, timeout=60)
        try:
            response.raise_for_status()

        except requests.exceptions.HTTPError as error: 
            print(f"HTTP ERROR FOR IG SEND OF: {error}")
            raise
    elif(channel == "messenger"):
        #prepare request
        headers: dict[str, str] = {"Authorization": f"Bearer {MESSENGER_ACCESS_TOKEN}", "Content-Type": "application/json"}
        payload: dict[str, dict[str, str]] = {"recipient": {"id": recipient_id}, "message": {"text": msg}}

        response = requests.post(MESSENGER_SEND_URL,headers=headers, json=payload, timeout=60)
        try:
            response.raise_for_status()

        except requests.exceptions.HTTPError as error: 
            print(f"HTTP ERROR FOR MESSENGER SEND OF: {error}")
            raise
    else: 
        print(f"ERROR CHANNEL: {channel}, not supported meta sending channel yet")
        raise

#sender function for blooio
def send_blooio_message(recipient: str, msg: str) -> None: 
    #base url and token
    BLOOIO_BASE_URL: str = os.getenv("BLOOIO_BASE_URL") or ""
    BLOOIO_API_KEY = os.getenv("BLOOIO_API_KEY")

    blooio_send_url: str = f"{BLOOIO_BASE_URL}/chats/{quote(recipient, safe="")}/messages"
    headers: dict[str, str] = {"Authorization": f"Bearer {BLOOIO_API_KEY}", "Content-Type": "application/json"}
    payload: dict[str, str] = {"text": msg}

    response = requests.post(blooio_send_url, headers=headers, json=payload, timeout=60)

    try:
        response.raise_for_status()
    
    except requests.exceptions.HTTPError as error:
        print(f"HTTP ERROR FOR BLOOIO SEND OF: {error}")
        raise

#sender function to send messages to dev testing website
def send_test_site(recipient: str, msg: str) -> None:
    #url and key
    SITE_BASE_URL = os.getenv("SITE_BASE_URL")
    SITE_SEND_KEY = os.getenv("SITE_SEND_KEY")

    site_send_url: str = f"{SITE_BASE_URL}/chats/messages"
    headers: dict[str, str] = {"Authorization" : f"Bearer {SITE_SEND_KEY}", "Content-Type": "application/json"}
    payload: dict[str, str] = {"recipient": recipient, "text": msg}
    
    response = requests.post(site_send_url, headers=headers, json=payload) 

    try:
        response.raise_for_status()
    
    except requests.exceptions.HTTPError as error:
        print(f"HTTP ERROR FOR WEBSITE SEND OF: {error}")
        raise

#*****TYPING FUNCTIONS*****
def typing_effect(channel: str, recipient: str) -> None: 
    """
    A function to simulate typing effects, meant to be called on the particular thread for the user message_batch already processing
    """

    IG_SEND_URL: str = os.getenv("IG_SEND_URL")or ""
    MESSENGER_SEND_URL: str = os.getenv("MESSENGER_SEND_URL") or "" 
    IG_ACCESS_TOKEN = os.getenv("IG_ACCESS_TOKEN")
    MESSENGER_ACCESS_TOKEN = os.getenv("MESSENGER_ACCESS_TOKEN")

    BLOOIO_BASE_URL: str = os.getenv("BLOOIO_BASE_URL") or ""
    BLOOIO_API_KEY = os.getenv("BLOOIO_API_KEY")

    if(channel == "blooio"):
        typing_url: str = f"{BLOOIO_BASE_URL}/chats/{quote(recipient, safe='')}/typing"
        headers: dict[str, str] = {"Authorization": f"Bearer {BLOOIO_API_KEY}"}
    elif(channel == "ig"):
        typing_url: str = IG_SEND_URL
        headers: dict[str, str] = {"Authorization": f"Bearer {IG_ACCESS_TOKEN}", "Content-Type": "application/json"}
        payload: dict = {"recipient": {"id": recipient}, "sender_action": "typing_on"}
    elif(channel == "messenger"):
        typing_url: str = MESSENGER_SEND_URL
        headers: dict[str, str] = {"Authorization": f"Bearer {MESSENGER_ACCESS_TOKEN}", "Content-Type": "application/json"}
        payload: dict = {"recipient": {"id": recipient}, "sender_action": "typing_on"}
    else: 
        raise ValueError(f"Channel {channel} not supported for typing effects")
    
    #effects
    time.sleep(5)
    if(channel == "blooio"):
        requests.post(typing_url, headers=headers, timeout=10)
    else:
        requests.post(typing_url, headers=headers, json=payload, timeout=10)
    
    #blooio stops with a delete, meta wants a typing_off instead
    time.sleep(7)
    if(channel == "blooio"):
        requests.delete(typing_url, headers=headers, timeout=10)
    else:
        payload["sender_action"] = "typing_off"
        requests.post(typing_url, headers=headers, json=payload, timeout=10)

