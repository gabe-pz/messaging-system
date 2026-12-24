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
    print("B_O BRANCH")
    state_as_str: str = json.dumps(state, ensure_ascii=False)
    b_o_details: str = json.dumps(business_details, ensure_ascii=False)
    #*****GENERATOR******
    generator_results: tuple[str, str, str, float, int, int] = age.generator(state_as_str, system_prompt, B_O_GENERATOR_MAX_TOKENS,
                                                                                        B_O_GENERATOR_EFFORT_LEVEL, b_o_details) 
    system_reply: str = generator_results[0]
    age.log_generator_output(generator_results)

    return system_reply
