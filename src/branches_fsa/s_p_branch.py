#branch functions
import includes.branch_and_route.age_functions as age_functions 

#system prompts 
import src.instructions.branches_fsa_instructions.s_p_system_prompts as s_p_system_prompts

#examples 
import src.examples.branches_fsa_exs.s_p_exs as s_p_exs


import json



#S_P BRANCH
def service_and_pricing_branch(state: dict, id: str, fsa_services: list) -> str:
    #*****SET MODEL PARAMETERS*****
    #confidence thresholds
    analyzer_confidence_threshold: float = 0.65
    enforcer_confidence_theshold: float = 0.65
    
    #gen and regen parameters
    generator_max_tokens: int = 30000 
    generator_effort_level: str = "medium"
    
    regenerator_max_tokens: int = 32000 
    regenerator_effort_level: str = "high"

    #*****OPEN FILES*****
    with open("details-json/service_pricing_details.json", "r") as file: 
        s_p_details_dict: dict = json.load(file)
    
    #******ANALYZE******
    analyzer_questions_list: list[dict] = []
    for service in fsa_services: 
        analyzer_questions_list.append({"type" : "noul", "instructions" : f"Is the customers message asking about {service} in 'current_user_message'? \n\n {s_p_exs.s_p_analyzer_examples(service)}"})

    s_p_analyze: list = age_functions.analyze(analyzer_questions_list, s_p_details_dict, analyzer_confidence_threshold, "s", state)
    
    #*******GENERATE******
    s_p_generator_reply: str = age_functions.generator(state, s_p_analyze, s_p_system_prompts.s_p_generator_system_prompt(), generator_max_tokens, generator_effort_level)


    #******ENFORCE****** 
    enforce_question: dict = {"type": "noul", "instructions": f"Is the agents response currenty going against any of the rules defined here(first read all, then answer)\n {s_p_exs.s_p_enforcer_examples()}"}
    s_p_enforce: bool = age_functions.enforcer(enforce_question, state, s_p_generator_reply, enforcer_confidence_theshold)
    
    #******REGEN********
    if(s_p_enforce):
        print("REGENERATING REPLY!")
        s_p_generator_reply = age_functions.regenerate(state, s_p_analyze, s_p_generator_reply, s_p_system_prompts.s_p_regenerator_system_prompt(), regenerator_max_tokens, regenerator_effort_level)

    print("First try reply") 
    return s_p_generator_reply



