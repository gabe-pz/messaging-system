from messaging_system._includes.log_tools import reddis_log
from messaging_system._includes.language_models import age 
from messaging_system._includes.language_models import model_calls 
from messaging_system._includes.language_models.checker.checker import check_info
from messaging_system.hils import send_hil

from messaging_system.branches.non_fsa_branches.c_s_branch import c_s_checker_prompts 
import json 


def custom_services_branch(state: dict, analyzer_instructions: dict[str, str], analyzer_criteria: dict[str, dict[str, str]], 
        system_prompts: dict[str, str], c_s_details_json_path: str, channel: str, id: str) -> str: 
    """
    # Process Defined:
    - takes in state and c_s_details then responds to user message, ending on question asking for pictures to price
      and puts into pending state for pictures
    - on next message from them, pertaining to c_s, after the ask for pictures, if it contains the pictures, the user 
      is then acknowledged, restricted, and a hil is sent. Else they are re-asked for pictures 
    
    
    # Instruction Format:
    - the analyzer instructions is the same as s_p
    - the analyzer criteria is the as s_p
    - for the system_prompts dict, the keys/values are as such: 
        "arh" : the system prompt for generator to acknowledge pics and msg, then code resticts and sends hil 
        "ar" : the system prompt for generator to acknowledge user message pertaining to c_s still and reask the user for pics
        "aa" : the system prompt for generator to acknowledge user message pertaining to c_s and ask for pictures to price c_s
    - no enforcers are used here
    """
    #*****PREP******
    state_as_str: str = json.dumps(state, ensure_ascii=False)

    with open(c_s_details_json_path, "r") as details_file:
        c_s_details_dict: dict = json.load(details_file)

    #*******STATE_CHECK*******
    pending_pics: str | None = reddis_log.read_value(f"pending_pics_{id}")

    #pending_pics
    if(pending_pics is not None): 
        #check if user has sent pic
        pics_sent_question: dict = {"type": "noul", "instructions": c_s_checker_prompts.c_s_pic_check_instructions(), 
                                    "criteria": c_s_checker_prompts.c_s_pic_check_criteria()}
        noul_question: dict = {"pic_sent": pics_sent_question} 
        pic_sent_dm_results: dict = model_calls.decision_model_call(state_as_str, noul_question)
        pic_sent_result: float = pic_sent_dm_results["answers"]["pic_sent"]["noul"] 

        if(pic_sent_result > 0.65):
            #acknowledge pics
            arh_prompt: str = system_prompts["arh_system_prompt"]
            generator_results: tuple[str, str, str, float, int, int] = age.generator(state_as_str, arh_prompt)
            generator_reply: str = generator_results[0]
            
            #restrict
            reddis_log.write_value(f"restricted_{id}", "1")
            reddis_log.delete_value(f"pending_pics_{id}")

            #send_hil
            send_hil.hil_send_discord("custom job", channel, id)

            return generator_reply
        else:
            #acknowledge message and reask
            ar_prompt: str = system_prompts["arh_system_prompt"]
    
            generator_results: tuple[str, str, str, float, int, int] = age.generator(state_as_str, ar_prompt)
            generator_reply: str = generator_results[0]
         
            return generator_reply

    #*****ANALYZE*****
    analyzer_results: tuple[str, list[str]] = age.analyze(state_as_str, analyzer_instructions, analyzer_criteria, "c_s",
                                                    c_s_details_dict)
    analyzer_details: str = analyzer_results[0]
    analyzer_codes: list[str] = analyzer_results[1]

    #*****CHECKER STEP*****
    check_details: bool = check_info(id, state_as_str, analyzer_details)
    if(check_details):
        reddis_log.write_value(f"checker_restricted_{id}", "checker_restricted")
        send_hil.dev_send_discord("checker_restricted", id)
        return ""

    #******GENERATE***** 
    aa_prompt: str = system_prompts["aa_system_prompt"] 
    generator_results: tuple[str, str, str, float, int, int] = age.generator(state_as_str, aa_prompt, 
                                                                    20000, "high", analyzer_details) 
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
    print(f"SYSTEM_COST: {system_cost}")
    print(f"PROMPT_TOKENS: {system_reasoning}")
    print(f"CACHED_TOKENS: {generator_results}")
    print()

    #******STATE UPDATE*****
    reddis_log.write_value(f"pending_pics_{id}", "1")

    return system_reply 



    


