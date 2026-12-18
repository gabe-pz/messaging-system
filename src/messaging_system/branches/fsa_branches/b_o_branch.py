from messaging_system._includes.language_models import age 
import json

B_O_GENERATOR_MAX_TOKENS: int = 18000
B_O_GENERATOR_EFFORT_LEVEL: str = "medium"

def business_operations_branch(state: dict, system_prompt: str, b_o_details_json_path: str) -> str:
    #*****PREP*****
    state_as_str: str = json.dumps(state, ensure_ascii=False)
    with open(b_o_details_json_path, "r") as details_file: 
        b_o_details_dict: dict = json.load(details_file)

    b_o_details: str = json.dumps(b_o_details_dict, ensure_ascii=False)

    #*****GENERATOR******
    generator_results: tuple[str, str, str, float, int, int] = age.generator(state_as_str, system_prompt, B_O_GENERATOR_MAX_TOKENS,
                                                                                        B_O_GENERATOR_EFFORT_LEVEL, b_o_details)
    system_reply: str = generator_results[0]


    return system_reply
