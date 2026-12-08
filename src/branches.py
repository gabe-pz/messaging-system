import includes.branch_and_route.age_functions as age_functions 

#analyzer and enforcer examples
import src.examples.s_p.s_p_analyzer_exs as s_p_analyzer_exs
import src.examples.s_p.s_p_enf_exs as s_p_enf_exs


#system prompts
import src.instructions.s_p.s_p_gen_sys_pr as s_p_gen_sys_pr

import json

FSA_SERVICES: list = ["window tint", "clear paint protection film(PPF)"]

#S_P BRANCH
def service_and_pricing_branch(state: dict, id: str) -> str:
    #*****SET MODEL PARAMETERS*****
    analyzer_confidence_threshold: float = 0.65
    enforcer_confidence_theshold: float = 0.65
    max_tokens: int = 30000 
    effort_level: str = "medium"
    
    #*****OPEN FILES*****
    with open("details-json/service_pricing_details.json", "r") as file: 
        s_p_details_dict: dict = json.load(file)
    
    #formulate the questions
    analyzer_questions_list: list[dict] = []
    for service in FSA_SERVICES: 
        analyzer_questions_list.append({"type" : "noul", "instructions" : f"Is the customers message asking about {service} in 'current_user_message'? \n\n {s_p_analyzer_exs.s_p_analyzer_examples(service)}"})

    s_p_analyze: list = age_functions.analyze(analyzer_questions_list, s_p_details_dict, analyzer_confidence_threshold, "s", state)
    
    #determine the reply
    s_p_generator_reply: str = age_functions.generator(state, s_p_analyze, s_p_gen_sys_pr.s_p_generator_system_prompt(), max_tokens, effort_level)

    
    #create the enforcer question 
    enforce_question: dict = {"type": "noul", "instructions": f"Is the agents response currenty going against any of the rules defined here(first read all, then answer)\n {s_p_enf_exs.s_p_enforcer_examples()}"}
    s_p_enforce: bool = age_functions.enforcer(enforce_question, state, s_p_generator_reply, enforcer_confidence_theshold)


    if(s_p_enforce):
        pass 

    return s_p_generator_reply

