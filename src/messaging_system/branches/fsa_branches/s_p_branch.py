from messaging_system._includes.language_models import age 
import json,os

S_P_ANALYZER_CONFIDENCE_THRESHOLD: float = 0.65

S_P_GENERATOR_MAX_TOKENS: int = 32000
S_P_GENERATOR_EFFORT_LEVEL: str = "high"

S_P_ENFORCER_CONFIDENCE_THRESHOLD: float = 0.7

S_P_REGENERATOR_MAX_TOKENS: int = 48000 
S_P_REGENERATOR_EFFORT_LEVEL: str = "high"

def services_prices_branch(state: dict, analyzer_instructions: dict[str, str], analyzer_criteria: dict[str, dict[str, str]], system_prompts: dict[str, str], enforcer_instructions: list[str], 
    s_p_details_dict: dict) -> str:
    state_as_text: str = json.dumps(state, ensure_ascii=False)
    
    #*****ANALYZE*****
    analyzer_results: tuple[str, list[str]] = age.analyze(state_as_text, analyzer_instructions, analyzer_criteria, "s_p",s_p_details_dict, S_P_ANALYZER_CONFIDENCE_THRESHOLD)
    analyzer_details: str = analyzer_results[0]
    analyzer_codes: list[str] = analyzer_results[1]

    #******GENERATOR******
    generator_system_prompt: str = system_prompts["s_p_generator_system_prompt"]
    generator_results: tuple[str, str, str, float, int, int] = age.generator(state_as_text, generator_system_prompt, S_P_GENERATOR_MAX_TOKENS, S_P_GENERATOR_EFFORT_LEVEL, analyzer_details)
    system_reply: str = generator_results[0]
    system_reasoning: str = generator_results[1]
    system_finish_reason: str = generator_results[2]
    system_cost: float = generator_results[3]

    #******ENFORCER*****
    enforcer_results: tuple[bool, str] = age.enforcer(state_as_text, system_reply, enforcer_instructions, S_P_ENFORCER_CONFIDENCE_THRESHOLD)

    if(enforcer_results[0]):
        violation_reason: str = enforcer_results[1]
        regenerator_system_prompt: str = system_prompts["s_p_regenerator_system_prompt"]

        regenerator_results: tuple[str, str, str, float, int, int] = age.generator(state_as_text, regenerator_system_prompt, S_P_REGENERATOR_MAX_TOKENS, 
            S_P_REGENERATOR_EFFORT_LEVEL, analyzer_details, system_reply, violation_reason)

        system_reply = regenerator_results[0]
        system_cost += regenerator_results[3]
        
        return system_reply


    return system_reply

