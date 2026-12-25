from dotenv import load_dotenv
import requests, os, json


# API key
load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")

GENERATORS_URL: str = "https://openrouter.ai/api/v1/chat/completions"

GENERATOR_MODEL: str = "mistralai/mistral-5-flash"
MODEL_FALLBACK_LIST: list[str] = [
    "deepseek/deepseek-v4.1-flash-latest",
    "z-ai/glm-5.3-flash",
    "moonshotai/kimi-k3.2-flash"
]

DECISIONS_URL: str = "https://openrouter.ai/api/v1/decisions"
DECISIONS_MODEL: str = "typesafe/jev-1.16"


def return_data(result: dict) -> tuple[str, str, str, float, int, int]:
    choices: dict = result["choices"][0]
    messages: dict = choices["message"]

    # output results
    llm_reply: str = messages["content"]
    llm_reasoning: str = messages.get("reasoning", "")
    finish_reason: str = choices["finish_reason"]

    # usage results
    usage: dict = result["usage"]

    cost: float = usage.get("cost", "")
    prompt_tokens: int = usage["prompt_tokens"]
    cached_tokens: int = usage.get("prompt_tokens_details", {}).get("cached_tokens", 0)

    return (llm_reply, llm_reasoning, finish_reason, cost, prompt_tokens, cached_tokens)


def response_data(response) -> tuple[str, str, str, float, int, int]:
    response.raise_for_status()
    result: dict = response.json()
    tuple_data: tuple = return_data(result)
    return tuple_data


def model_fallbacks(headers, payload) -> tuple:

    for model in MODEL_FALLBACK_LIST:
        payload["model"] = model
    
        #timeout guard, in case fail due to timeout, go to next model in chain
        try:
            response = requests.post(
                GENERATORS_URL, headers=headers, json=payload, timeout=60
            )
        except requests.exceptions.RequestException as error:
            print(f"Fallback model {model} request error: {error}")
            continue#go to next model if time out 

        if(response.status_code < 400):
            return (True, response_data(response))

    return (False, ())


def decision_model_call(state: str, questions: dict) -> dict:
    """
    - state is what give the decision model to use to decide on
    - questions is a dict, with key(s) codes for each question asking, and value of for the keys, is type, instructions, and criteria(optional)
    """

    headers: dict = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }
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


def llm_call(system_prompt: str, user_msg: str, max_tokens: int, effort: str) -> tuple[str, str, str, float, int, int]:
    # system prompt
    system_block: dict = {
        "type": "text",
        "text": system_prompt,
        "cache_control": {"type": "ephemeral"},
    }
    system_message: dict = {"role": "system", "content": [system_block]}

    #form the user message
    user_message: dict = {"role": "user", "content": user_msg}

    #prepare the request
    headers: dict = {
        "Authorization": f"Bearer {OPENROUTER_API_KEY}",
        "Content-Type": "application/json",
    }
    provider_settings: dict = {"order": ["z-ai"], "allow_fallbacks": True}
    reasoning_settings: dict = {"effort": effort}
    payload: dict = {
        "model": GENERATOR_MODEL,
        "messages": [system_message, user_message],
        "provider": provider_settings,
        "reasoning": reasoning_settings,
        "max_tokens": max_tokens,
    }

    #send request, no response at all still goes to the fallbacks
    response = None

    try:
        response = requests.post(GENERATORS_URL, headers=headers, json=payload, timeout=60)

    except requests.exceptions.RequestException as error:
        print(f"Main model request error: {error}")

    if(response is not None and response.status_code < 400):
        return response_data(response)

    else:
        model_fallback_results: tuple = model_fallbacks(headers, payload)

        if(not model_fallback_results[0]):
            print(f"FALLBACK FAILED FOR ALL MODELS IN LIST! VERY WELL MAY BE COOKED")
            raise

        return model_fallback_results[1]
