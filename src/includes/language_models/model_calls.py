from dotenv import load_dotenv
import requests, os, json


#API key
load_dotenv() 
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

GENERATORS_URL: str = "https://openrouter.ai/api/v1/chat/completions"
GENERATOR_MODEL: str = "z-ai/glm-5.3-flash"
GENERATOR_MODEL_FALLBACK: str = "deepseek/deepseek-v4.1-flash-1214"

DECISIONS_URL: str = "https://openrouter.ai/api/alpha/decisions"
DECISIONS_MODEL: str = "typesafe/jev-latest"



#call to decision model
def decision_model_call(state: str, questions: dict) -> dict:
    headers: dict = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"}
    payload: dict = {"model": DECISIONS_MODEL, "state": state, "questions": questions}

    #send the request 
    response = requests.post(DECISIONS_URL, headers=headers, json=payload, timeout=10)
    
    #error checking
    try:
        response.raise_for_status() 
        result: dict = response.json()

        return result

    except requests.exceptions.HTTPError as error:
        print(f"Ran into HTTP error: {error}")
        raise

#call to llm
def llm_call(system_prompt: str, user_msg: str, max_tokens: int, effort: str) -> str:
    #system prompt
    system_block: dict = {"type": "text", "text": system_prompt, "cache_control": {"type": "ephemeral"}}
    system_message: dict = {"role": "system", "content": [system_block]}

    #form the user message
    user_message: dict = {"role": "user", "content": user_msg}

    #prepare the request
    headers: dict = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"}
    provider_settings: dict = {"order": ["z-ai"], "allow_fallbacks": True}
    reasoning_settings: dict = {"effort": effort}
    payload: dict = {"model": GENERATOR_MODEL, "messages": [system_message, user_message], "provider": provider_settings, "reasoning": reasoning_settings, "max_tokens": max_tokens}

    #send request
    response = requests.post(GENERATORS_URL, headers=headers, json=payload, timeout=60)

    try: 
        response.raise_for_status()

        #grab reply
        result: dict = response.json()
        llm_reply: str = result["choices"][0]["message"]["content"]

        return llm_reply
    
    except requests.exceptions.HTTPError as error:
        print(f"Ran into HTTP error: {error}")
        print("Trying fallback model")
        
        payload["model"] = GENERATOR_MODEL_FALLBACK
        response = requests.post(GENERATORS_URL, headers=headers, json=payload, timeout=60)
        
        try:
            response.raise_for_status()

            #grab reply
            result: dict = response.json()
            llm_reply: str = result["choices"][0]["message"]["content"]

            return llm_reply
        except requests.exceptions.HTTPError as error: 
            print(f"Ran into HTTP error: {error}")
            print("Fallback failed, critical error")
            return "CRITICAL_ERROR!!"

