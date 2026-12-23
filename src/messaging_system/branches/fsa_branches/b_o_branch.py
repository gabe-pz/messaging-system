from messaging_system._includes.language_models import age 
import json

B_O_GENERATOR_MAX_TOKENS: int = 18000
B_O_GENERATOR_EFFORT_LEVEL: str = "medium"

def business_operations_branch(state: dict, system_prompt: str, business_details: dict) -> str:
    """
    # Process:
    - pass in the state and bizz details dict, then generates response
    - no a or e steps here
    """
    state_as_str: str = json.dumps(state, ensure_ascii=False)
    b_o_details: str = json.dumps(business_details, ensure_ascii=False)
    #*****GENERATOR******
    generator_results: tuple[str, str, str, float, int, int] = age.generator(state_as_str, system_prompt, B_O_GENERATOR_MAX_TOKENS,
                                                                                        B_O_GENERATOR_EFFORT_LEVEL, b_o_details) 
    system_reply: str = generator_results[0]
    system_reasoning: str = generator_results[1]
    system_finish_reason: str = generator_results[2]
    system_cost: float = generator_results[3]
    prompt_tokens: int = generator_results[4]
    cached_tokens: int = generator_results[5]
    
    print("***********DATA FOR GENERATOR STEP**********")
    print(f"SYSTEM_REPLY_1: {system_reply}")
    print(f"SYSTEM_REASING: {system_reasoning}")
    print(f"SYSTEM_FINISH_REASON: {system_finish_reason}") 
    print(f"SYSTEM_COST: {system_cost}")
    print(f"PROMPT_TOKENS: {prompt_tokens}")
    print(f"CACHED_TOKENS: {cached_tokens}")
    print()

    return system_reply
