from dotenv import load_dotenv
import os, requests

load_dotenv()

#access tokens
IG_ACCESS_TOKEN = os.getenv("IG_ACCESS_TOKEN")
MESSENGER_ACCESS_TOKEN = os.getenv("MESSENGER_ACCESS_TOKEN")

def username_ig(ig_id: str) -> str:
    instagram_username_url: str = f"https://graph.instagram.com/v25.0/{ig_id}"
    headers: dict[str, str] = {"Authorization": f"Bearer {IG_ACCESS_TOKEN}"}
    params: dict[str, str] = {"fields": "username"}
    
    response = requests.post(instagram_username_url, headers=headers, params=params, timeout=60)
    try: 
        response.raise_for_status()
        
        username: str = response.json()["username"]
        
        return username

    except requests.exceptions.HTTPError as error:
        print(f"HTTP ERROR for grab IG username: {error}")
    
    #return ig_id in case run into error
    return ig_id

def username_messenger(messenger_id: str) -> str:
    messenger_username_url: str = "https://graph.facebook.com/v25.0/me/conversations"
    headers: dict[str, str] = {"Authorization": f"Bearer {MESSENGER_ACCESS_TOKEN}"}
    params: dict[str, str] = {"user_id": messenger_id, "fields": "participants"}
    
    response = requests.get(messenger_username_url, headers=headers, params=params, timeout=60)

    try:
        response.raise_for_status()

        for conversation in response.json().get("data", []):
            for participant in conversation.get("participants", {}).get("data", []):
                if(participant.get("id") == messenger_id):
                    return participant.get("name", messenger_id)
    
    except requests.exceptions.HTTPError as error: 
        print(f"HTTP ERROR FOR GRABBING MESSENGER USERNAME OF: {error}")

    #return id in the case run into error
    return messenger_id


#GRAB USERNAMES FOR CHANNEL 
def username(id: str, channel: str) -> str:
    if(channel == "ig"):
        return username_ig(id)

    elif(channel == "messenger"):
        return username_messenger(id)

    else:
        return id
