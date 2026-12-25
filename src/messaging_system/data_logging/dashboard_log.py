from dotenv import load_dotenv
import requests, os 

load_dotenv()
DASHBOARD_URL: str = os.getenv("DASHBOARD_URL") or ""
DASHBOARD_KEY: str | None = os.getenv("DASHBOARD_KEY")

def log_to_dashboard(state: dict, more_info: dict, attatchments: list[str] = []) -> None:
    headers: dict[str, str] = {"Authorization": f"Bearer {DASHBOARD_KEY}", "Content-Type": "application/json"}
    
    if(attatchments != []):
        body: dict = {"state": state, "more_info": more_info, "attatchments" : attatchments}
    else:
        body: dict = {"state": state, "more_info": more_info}

    response = requests.post(DASHBOARD_URL, headers=headers, json=body, timeout=15)

    #error check
    try:
        response.raise_for_status()

    except requests.exceptions.HTTPError as error:
        print(f"LOG TO DASH HTTP ERROR: {error}")
        raise
