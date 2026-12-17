import messaging_system._includes.language_models.model_calls as model_call
import requests, json 

#main analyze function
def analyze(state: str, analyzer_instructions: str, analyzer_criteria: str, questions: list[str], branch: str, confidence_threshold: float, details_dict: dict) -> tuple:
    """
    For some given dict of details, and a state in a branch, a decision model analyzes the state using given instructions and criteria.  
    Returns all the details needed for the particular state in the format:
        returns (details as string, keys for the details)
    """
    #create the noul questions
    analyzer_question: dict = {"type" : "noul", "instructions" : analyzer_instructions, "criteria" : analyzer_criteria}    
    noul_questions: dict = {}
    for i, question in enumerate(questions):
        noul_questions[f"{branch}_{i}"] = question
        
    
    #analyze
    analyzer_result = model_call.decision_model_call(state, noul_questions) 

    #get results from analyzer 
    details: str = ""
    codes: list[str] = []
    for code in noul_questions:
        probability_yes: float = analyzer_result["answers"][code]["noul"]

        if(probability_yes > confidence_threshold):
            details += f"{json.dumps(details_dict[code])}\n\n"
            codes.append(code)

    return (details, codes)

#main generate function
def generator(state: str, system_prompt: str, max_tokens: int, effort_level: str, details: str = "", system_response: str = "") -> tuple:
    """
    Return is: 
        (llm_reply, llm_reasoning, finish_reason, cost, prompt_tokens, cached_tokens)
    """
    if(details != "" and system_response != ""):
        user_msg: str = f"DETAILS:\n{details}\n\n\nSTATE:\n{state}\n\n\nRESPONSE_THAT_WAS_FLAGGED:\n{system_response}"
    elif(details != ""):
        user_msg: str = f"DETAILS:\n{details}\n\n\nSTATE:\n{state}"
    elif(system_response != ""):
        user_msg: str = f"STATE:\n{state}\n\n\nRESPONSE_THAT_WAS_FLAGGED:\n{system_response}"
    else:
        user_msg: str = f"STATE:\n{state}"

    model_reply_data: tuple = model_call.llm_call(system_prompt, user_msg, max_tokens, effort_level)

    return model_reply_data

#main enforce function
def enforcer(enforcer_instructions: str, enforcer_criteria: dict, state: str, what_to_analyze: str, confidence_threshold: float) -> bool: 
    """
    For some state and what to analyze about the state, a DM determines if the part of the state is in_violation of anything given by the instructions and criteria
    """
    enforcer_question: dict = {"type" : "noul", "instructions" : enforcer_instructions, "criteria" : enforcer_criteria}    
    noul_question: dict = {"is_violation" : enforcer_question} 

    #assemble the state
    enforce_state: str = f"STATE:\n{state}\n\n\nWHAT TO ANALYZE:\n{what_to_analyze}"
    
    #prepare question to send
    enforcer_result = model_call.decision_model_call(enforce_state, noul_question)

    probability_yes: float = enforcer_result["answers"]["is_violation"]["noul"]

    if(probability_yes > confidence_threshold):
        return True 

    return False


