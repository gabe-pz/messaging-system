import includes.language_models.model_calls as model_call
import requests, json 

#main analyze function
def analyze(questions: list[dict], details_dict: dict, confidence_threshold: float, branch: str, state: dict) -> list:
    #assemble questions 
    analyzer_questions: dict = {}
    for i, question in enumerate(questions): 
        analyzer_questions[f"{branch}_{i}"] = question
    
    #analyzer result
    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":")) 
    analyzer_result = model_call.decision_model_call(state_as_text, analyzer_questions) 

    #get results from analyzer 
    analyzer_results: list[str] = []
    for name in analyzer_questions:
        probability_yes: float = analyzer_result["answers"][name]["noul"]

        if(probability_yes > confidence_threshold):
            analyzer_results.append(name)
    
    #grab then return the details for those 
    details: list = []
    for analyzer_result in analyzer_results:
        details.append(details_dict[analyzer_result])

    return details

#main generate function
def generator(state: dict, detail_list: list, system_prompt: str, max_tokens: int, effort_level: str) -> str:

    #compact json with no extra spaces or escaped unicode
    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":"))

    #assemble the details
    details: str = ""
    for detail in detail_list:
        details += json.dumps(detail) + "\n"

    #create the text to pass
    user_msg: str = f"DETAILS: {details}\n STATE: {state_as_text}"

    return model_call.llm_call(system_prompt, user_msg, max_tokens, effort_level)

#main enforce function
def enforcer(enforcer_question: dict, state: dict, system_response: str, confidence_threshold) -> bool: 
    
    #assemble the question 
    enforce_q: dict = {"enforce_A": enforcer_question}
    
    #assemble the state
    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":")) 
    enforce_state: str = f"STATE: {state_as_text}\nSYSTEM_RESPONSE:\n{system_response}"

    enforcer_result = model_call.decision_model_call(enforce_state, enforce_q)

    probability_yes: float = enforcer_result["answers"]["enforce_A"]["noul"]

    if(probability_yes > confidence_threshold):
        return True 

    return False

#main regen function
def regenerate(state: dict, detail_list: list, system_response: str, system_prompt: str, max_tokens: int, effort_level: str) -> str:
    #compact json with no extra spaces or escaped unicode
    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":"))

    #assemble the details
    details: str = ""
    for detail in detail_list:
        details += json.dumps(detail) + "\n"

    #create the text to pass
    user_msg: str = f"DETAILS: {details}\n STATE: {state_as_text}\n FLAGGED_RESPONSE: {system_response}"

    return model_call.llm_call(system_prompt, user_msg, max_tokens, effort_level)
