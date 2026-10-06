from dotenv import load_dotenv
import requests, os, json


#API key
load_dotenv() 
OPENROUTER_API_KEY: str = os.getenv("OPENROUTER_API_KEY")

#JEV model for R, A, and E
DECISIONS_URL: str = "https://openrouter.ai/api/alpha/decisions"
ROUTER_MODEL: str = "typesafe/jev-1.13"

#GLM model for G and Potentially E
GENERATORS_URL: str = "https://openrouter.ai/api/v1/chat/completions"
GENERATOR_MODEL: str = "z-ai/glm-5.3"


#call to llm generator model
def call_llm(system_prompt: str, state: dict, details: list, max_tokens: int) -> str:
    #system prompt
    system_block: dict = {"type": "text", "text": system_prompt, "cache_control": {"type": "ephemeral"}}
    system_message: dict = {"role": "system", "content": [system_block]}

    #formulate the state as text
    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":")) 

    #form the user message
    user_text: str = ""
    if(details != []):
        #assemble the details
        details: str = ""
        for service_detail in service_details:
            details += json.dumps(service_detail) + "\n"

        user_text = f"DETAILS: {details}\n STATE: {state_as_text}"

    else: 
        user_text = f"STATE: {state_as_text}"

    user_message: dict = {"role": "user", "content": user_text}

    #prepare the request
    headers: dict = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"}
    provider_settings: dict = {"order": ["z-ai"], "allow_fallbacks": True}
    reasoning_settings: dict = {"effort": "medium"}
    payload: dict = {"model": GENERATOR_MODEL, "messages": [system_message, user_message], "provider": provider_settings, "reasoning": reasoning_settings, "max_tokens": 8000}

    #send request
    response = requests.post(GENERATORS_URL, headers=headers, json=payload, timeout=60)
    response.raise_for_status()

    #grab reply
    result: dict = response.json()
    llm_reply: str = result["choices"][0]["message"]["content"]


    return llm_reply



