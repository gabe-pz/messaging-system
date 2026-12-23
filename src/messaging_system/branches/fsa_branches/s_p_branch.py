from messaging_system._includes.language_models import age 
from messaging_system._includes.language_models.checker.checker import check_info 
from messaging_system._includes.log_tools import reddis_log
from messaging_system.hils import send_hil

import json

#PARAMETERS
S_P_ANALYZER_CONFIDENCE_THRESHOLD: float = 0.65

S_P_GENERATOR_MAX_TOKENS: int = 32000
S_P_GENERATOR_EFFORT_LEVEL: str = "high"

S_P_ENFORCER_CONFIDENCE_THRESHOLD: float = 0.7

S_P_REGENERATOR_MAX_TOKENS: int = 48000 
S_P_REGENERATOR_EFFORT_LEVEL: str = "high"

def services_prices_branch(id: str, state: dict, analyzer_instructions: dict[str, str], analyzer_criteria: dict[str, dict[str, str]], 
    system_prompts: dict[str, str], enforcer_instructions: list[str], s_p_details_json_path: str) -> str:
    """
    - takes in state and s_p details then goes through the full AGE steps to produce reply
    - for analyzer_instructions dict the keys/values are as such: 
        keys -> s_p_i -> the service code for a particular service
        values for a s_p_i -> the question to ask analyzer if the state pertains to the particular service
    - for analyzer_criteria dict the keys/values are as such:
        keys are the same as analyzer_instructions
        values for a particular s_p_i -> a dict with 2 keys: 
            - either true or false, where true is a string explaining to jev, what it means to be true, and same for false
    - for system_prompts dict, the keys/values are as such: 
        s_p_generator_system_prompt : gen system_prompt
        s_p_regenerator_system_prompt : regen system_prompt
    - for enforcer_instructions, it is a list of particular questions to ask jev to determine if generated response violates any
    """
    #*****PREP*****
    state_as_text: str = json.dumps(state, ensure_ascii=False)

    with open(s_p_details_json_path, "r") as details_file:
        s_p_details_dict: dict = json.load(details_file)
    

    
    #*****ANALYZE*****
    analyzer_results: tuple[str, list[str]] = age.analyze(state_as_text, analyzer_instructions, analyzer_criteria, "s_p",
                                                                    s_p_details_dict, S_P_ANALYZER_CONFIDENCE_THRESHOLD)
    #results
    analyzer_details: str = analyzer_results[0]
    analyzer_codes: list[str] = analyzer_results[1]

    #*****CHECKER STEP*****
    check_details: bool = check_info(id, state_as_text, analyzer_details)
    if(check_details):
        print("checker fired TRUE, do not have the needed info to answer this question, contacting dev...")
        reddis_log.write_value(f"checker_restricted_{id}", "checker_restricted")
        send_hil.dev_send_discord("checker_restricted", id)
        return ""

    #******GENERATOR******
    generator_system_prompt: str = system_prompts["s_p_generator_system_prompt"]
    generator_results: tuple[str, str, str, float, int, int] = age.generator(state_as_text, generator_system_prompt,
                                                                    S_P_GENERATOR_MAX_TOKENS, S_P_GENERATOR_EFFORT_LEVEL, 
                                                                    analyzer_details)

    #results
    system_reply: str = generator_results[0]
    system_reasoning: str = generator_results[1]
    system_finish_reason: str = generator_results[2]
    system_cost: float = generator_results[3]
    prompt_tokens: int = generator_results[4]
    cached_tokens: int = generator_results[5]
    
    print("***********DATA FOR GENERATOR STEP**********")
    print(f"SYSTEM_REPLY_1: {system_reply}")
    print(f"SYSTEM_REASING: {system_reasoning}")
    print(f"SYSTEM_FINISH_REASON: {generator_results}") 
    print(f"SYSTEM_COST: {system_reply}")
    print(f"PROMPT_TOKENS: {system_reasoning}")
    print(f"CACHED_TOKENS: {generator_results}")
    print()


    #******ENFORCER*****
    enforcer_results: tuple[bool, str] = age.enforcer(state_as_text, system_reply, enforcer_instructions,
                                                S_P_ENFORCER_CONFIDENCE_THRESHOLD)
    
    print(f"ENFORCER RESULT: {enforcer_results[0]}")
    if(enforcer_results[0]):
        violation_reason: str = enforcer_results[1]
        print(f"VIOLATION_REASON: {violation_reason}")
        regenerator_system_prompt: str = system_prompts["s_p_regenerator_system_prompt"]

        regenerator_results: tuple[str, str, str, float, int, int] = age.generator(state_as_text, regenerator_system_prompt, 
                S_P_REGENERATOR_MAX_TOKENS, S_P_REGENERATOR_EFFORT_LEVEL, analyzer_details, system_reply, violation_reason)

        
        system_reply: str = regenerator_results[0]
        system_reasoning: str = regenerator_results[1]
        system_finish_reason: str = regenerator_results[2]
        system_cost: float = regenerator_results[3]
        prompt_tokens: int = regenerator_results[4]
        cached_tokens: int = regenerator_results[5] 
        print("***********DATA FOR REGENERATOR STEP**********")
        print(f"SYSTEM_REPLY_1: {system_reply}")
        print(f"SYSTEM_REASING: {system_reasoning}")
        print(f"SYSTEM_FINISH_REASON: {generator_results}") 
        print(f"SYSTEM_COST: {system_reply}")
        print(f"PROMPT_TOKENS: {system_reasoning}")
        print(f"CACHED_TOKENS: {generator_results}")
        print()

        return system_reply


    return system_reply

