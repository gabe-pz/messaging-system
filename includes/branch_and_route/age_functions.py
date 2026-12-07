import requests

OPENROUTER_API_KEY: str = ""
ROUTER_MODEL: str = ""
DECISIONS_URL: str = ""

def analyze(questions: list[dict], details_dict: dict, confidence_threshold: float, branch: str, state: dict):

    #assemble questions and setup request
    analyzer_questions: dict = {}
    for i, question in enumerate(questions): 
        analyzer_questions[f"{branch}_{i}"] = question

    headers: dict = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"}
    payload: dict = {"model": ROUTER_MODEL, "state": state, "questions": analyzer_questions}

    #send the request 
    response = requests.post(DECISIONS_URL, headers=headers, json=payload, timeout=10)
    response.raise_for_status()

    #extract response
    result: dict = response.json()

    #get results from analyzer 
    analyzer_results: list[str] = []
    for name in analyzer_questions:
        probability_yes: float = result["answers"][name]["noul"]

        if(probability_yes > confidence_threshold):
            analyzer_results.append(name)
    
    #grab then return the details for those 
    details: list = []
    for analyzer_result in analyzer_results:
        details.append(details_dict[analyzer_result])

    return details

#generator functions for service and pricing
def service_and_pricing_generator(state: dict, service_details: list) -> str:
    #compact json with no extra spaces or escaped unicode
    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":"))

    #assemble the details
    details: str = ""
    for service_detail in service_details:
        details += json.dumps(service_detail) + "\n"

    #create the text to pass
    user_text: str = f"SERVICE_DETAILS: {details}\n STATE: {state_as_text}"

    return nlpF.call_llm(spgSP.s_p_generator_system_prompt(), user_text, S_P_GEN_MAX_TOKENS, S_P_GEN_EFFORT)

#enforcment function for service and pricing
def service_and_pricing_enforcer(state: dict, response: str) -> bool:
    ENFORCE_CONFIDENCE_THREASHOLD: float = 0.65 

    enforce_question: dict = {"type": "noul", "instructions": f"Is the agents response currenty going against any of the rules defined here\n{spE.s_p_enforce()}\n?"}
    enforce_q: dict = {"enforce_A": enforce_question}

    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":"))

    #the checker needs the conversation to catch repeats, re-asks, and the ad car
    enforce_state: str = f"STATE: {state_as_text}\nAGENT_RESPONSE:\n{response}"

    #prepare request
    headers: dict = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"}
    payload: dict = {"model": ROUTER_MODEL, "state": enforce_state, "questions": enforce_q}

    #send request
    response = requests.post(DECISIONS_URL, headers=headers, json=payload, timeout=10)
    response.raise_for_status()

    #extract response
    result: dict = response.json()

    probability_yes: float = result["answers"]["enforce_A"]["noul"]

    if(probability_yes > ENFORCE_CONFIDENCE_THREASHOLD):
        return True 
    else: 
        return False

#regeneration functions for service and pricing
def service_and_pricing_regen(state: dict, service_details: list, response: str) -> str: 

    #compact json with no extra spaces or escaped unicode
    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":"))

    #assemble the details
    details: str = ""
    for service_detail in service_details:
        details += json.dumps(service_detail) + "\n"

    #create the text to pass
    user_text: str = f"SERVICE_DETAILS: {details}\n STATE: {state_as_text}\n FLAGGED_RESPONSE: {response}"

    return nlpF.call_llm(spRE.s_p_regenerator_sys_prompt(), user_text, S_P_REGEN_MAX_TOKENS, S_P_REGEN_EFFORT)
