import messaging_system._includes.language_models.model_calls as model_call
import requests, json 

def log_generator_output(generator_results: tuple[str, str, str, float, int, int]) -> None:

    system_reply: str = generator_results[0]
    system_reasoning: str = generator_results[1]
    system_finish_reason: str = generator_results[2]
    system_cost: float = generator_results[3]
    prompt_tokens: int = generator_results[4]
    cached_tokens: int = generator_results[5]

    print("***********Generator Data**********")
    print(f"SYSTEM_REPLY_1: {system_reply}")
    print(f"SYSTEM_REASING: {system_reasoning}")
    print(f"SYSTEM_FINISH_REASON: {system_finish_reason}") 
    print(f"SYSTEM_COST: {system_cost}")
    print(f"PROMPT_TOKENS: {prompt_tokens}")
    print(f"CACHED_TOKENS: {cached_tokens}")


def analyze(state: str, analyzer_instructions: dict[str, str], analyzer_criteria: dict[str, dict[str, str]], branch: str, details_dict: dict, confidence_threshold: float = 0.6) -> tuple[str, list[str]]: 
    """
    1. state is the particular state to analyze 
    2. analyzer_instructions is a dict with keys that are codes corresponding to particular service/operation, 
       and values are noul_questions asking jev, to determine if the state corresponds to the particular 
       service/operation for the current key
    3. analyzer_criteria is a dict with same kind of keys as analyzer_instructions, but with values that are dicts with 
       a true and false key, explaining to jev what it means for the state to correspond to particular service/operation 
       for current key, or not
    4. branch is the code for current branch 
    5. details_dict is the dict with keys as codes for particular services/operations, and values as details about that service/operation
    """
    
    analyzer_questions: dict[str, dict[str, str | dict[str, str]]] = {}

    for i in range(len(analyzer_instructions)):
        analyzer_questions[f"{branch}_{i}"] = {
                "type": "noul", "instructions": analyzer_instructions[f"{branch}_{i}"], "criteria": analyzer_criteria[f"{branch}_{i}"]
        }

    analyzer_result: dict = model_call.decision_model_call(state, analyzer_questions) 

    
    #get results from analyzer 
    details: str = ""
    codes: list[str] = []
    for code in analyzer_questions:
        probability_yes: float = analyzer_result["answers"][code]["noul"]

        if(probability_yes > confidence_threshold):
            details += f"{json.dumps(details_dict[code])}\n\n"
            codes.append(code)

    return (details, codes)

def generator(state: str, system_prompt: str, max_tokens: int=16000, effort_level: str="medium", details: str = "", system_response: str = "", violation_reason: str = "") -> tuple[str, str, str, float, int, int]:
    """
    Return is: 
        (llm_reply, llm_reasoning, finish_reason, cost, prompt_tokens, cached_tokens)
    """
    if(details != "" and system_response != ""):
        user_msg: str = f"DETAILS:\n{details}\n\nSTATE:\n{state}\n\nRESPONSE_THAT_WAS_FLAGGED:\n{system_response}\n\nREASON_VIOLATED:\n{violation_reason}"
    elif(details != ""):
        user_msg: str = f"DETAILS:\n{details}\n\n\nSTATE:\n{state}"
    elif(system_response != ""):
        user_msg: str = f"STATE:\n{state}\n\n\nRESPONSE_THAT_WAS_FLAGGED:\n{system_response}\n\nREASON_VIOLATED:\n{violation_reason}"
    else:
        user_msg: str = f"STATE:\n{state}"

    model_reply_data: tuple[str, str, str, float, int, int] = model_call.llm_call(system_prompt, user_msg, max_tokens, effort_level)

    return model_reply_data

def enforcer(state: str, system_response: str, enforcer_instructions: list[str], confidence_threshold: float=0.7) -> tuple[bool, str]:  
    """
    1. state is to use to give jev context on system_response
    2. system_response is the systems response to enforce
    3. enforcer_instructions is a list of arbitary questions(with optional examples) to have jev determine using the state and system_response, whether or not 
       the most recent response from the system violated rule asking about
    """
    enforcer_questions: dict = {}
    for i in range(len(enforcer_instructions)):
        enforcer_questions[f"violation_{i}"] = {
                "type": "noul", "instructions": enforcer_instructions[i]
        }

    #assemble the state
    enforce_state: str = f"STATE:\n{state}\n\n\nRESPONSE_TO_ANALYZE:\n{system_response}"
    
    #prepare question to send
    enforcer_result: dict = model_call.decision_model_call(enforce_state, enforcer_questions)
    violations: list[str] = []

    for i, violation in enumerate(enforcer_questions):
        probability_yes: float = enforcer_result["answers"][violation]["noul"]

        if(probability_yes > confidence_threshold):
            violations.append(enforcer_instructions[i])
    
    if(violations != []):
        return (True, f"THE_SYSTEM_RESPONSE_VIOLATED_THE_FOLLOWING_RULES: {violations}")

    return (False, "")
