from messaging_system._includes.language_models import branch_functions as bf 
from messaging_system._includes.language_models import model_calls 
from messaging_system._includes.log_tools import redis_log

from messaging_system.branches import fsa_branches as fsb
from messaging_system.hils import send_hil

import json 

check_pic_instructions: str = """ 
    # Instructions:

    The state holds the users current message and the message history. The system has already asked the user for a
    picture, in order to quote the custom service they asked about.

    # Question:

    Does the users current message contain a picture or video of what they want quoted?

    # Rules:

    - Judge the current message only, use the message history just to understand what they want quoted
    - The media itself must be there, talking about a picture or promising to send one does not count
"""
check_pic_criteria: dict = {
    "true": """The users current message contains a picture or video, and it corresponds to what they want 
                    quoted""",
    "false": """The users current message contains NO picture or video, or the one it contains does NOT 
                    correspond to what they want quoted""",
}

def pics_analyze_gen(state: dict, analyzer_instructions: dict[str, str], analyzer_criteria: dict[str, dict[str, str]],
                     system_prompts: dict[str, str], details_json_path: str, check: bool, branch_code: str, channel: str, 
                     id: str, model_parameters: dict) -> tuple[str, list[str]]: 
    """
    - This function takes in the state, analyzes it and produces details needed for a response, where the response is always asking the user 
      to send a picture of a particular thing they are wanting a service done on, that is needed to be quoted by humans. 
    - It updates the state after asked for pics, then each time after it checks if sent, if they were, restricts user and send hil, else reasks 
    - Return is: (system_reply, analyzer_codes)

    # Some Parameters
    1. analyzer_instructions has keys of the service codes in the format of 
        key -> service_code_i 
       with values of the question to jev, to determine whether or not the state correponds to that service the code repersents, i.e 
        value -> "Does the current state belong to {service}"
    2. analyzer_criteria has the same keys of that for analyzer_instructions but the values are a dict, with the keys of 
        key -> "true" OR "false""
       and values explaining to jev, what it means for the particular service code asking about to correponds to either true or false, i.e 
        value -> "The state is to be corresponing to {service} if ..." OR "The state does not correponds to any of the following things...."
    3. system_prompts are the prompts for the generator step, for each particular thing asking, the keys and values are as follows: 
        "aa_system_prompt" -> the system prompt for acknowledging then asking for pictures for human to quote
        "arh_system_prompt" -> the system prompt for acknowledging users pictures sent, then restrict and sending hil for human to quote
        "ar_system_prompt" -> the system prompt for acknowledging users message, that did not contain pics after asked, then re-asking for them
    """

    #*****PREP******
    state_as_str: str = json.dumps(state, ensure_ascii=False)
    with open(details_json_path, "r") as details_file:
        details_dict: dict = json.load(details_file)

    #*******STATE_CHECK*******
    pending_pics: str | None = redis_log.read_value(f"pending_pics_{id}")

    #pending_pics
    if(pending_pics is not None): 
        #check if user has sent pic if asked for one
        pics_sent_question: dict = {"type": "noul", "instructions": check_pic_instructions, "criteria": check_pic_criteria}
        noul_question: dict = {"pic_sent": pics_sent_question} 
        pic_sent_dm_results: dict = model_calls.decision_model_call(state_as_str, noul_question)
        pic_sent_result: float = pic_sent_dm_results["answers"]["pic_sent"]["noul"] 
        print(f"Picture sent result: {pic_sent_result}")

        if(pic_sent_result > 0.65):
            #acknowledge pics
            arh_prompt: str = system_prompts["arh_system_prompt"]
            generator_results = bf.generator(state_as_str, arh_prompt)
            system_reply: str = generator_results[0]
            bf.log_generator_output(generator_results)

            #restrict
            print("User is restricted. Waiting on human to price")
            redis_log.write_value(f"restricted_{id}", "1")
            redis_log.delete_value(f"pending_pics_{id}")

            #send_hil
            send_hil.hil_send_discord("custom job", id, channel)
            print("hil sent to discord")

            print("*"*40)
            return (system_reply, [])

        else:
            #acknowledge message and Re-ask
            ar_prompt: str = system_prompts["ar_system_prompt"] 
            generator_results: tuple[str, str, str, float, int, int] = bf.generator(state_as_str, ar_prompt)
            system_reply: str = generator_results[0]
            bf.log_generator_output(generator_results)
            
            print("*"*40)
            return (system_reply, []) 
   
    #******ANALYYZE AND GENERATE****** 
    analyze_gen_results: tuple[str, list[str]]= fsb.analyze_gen(state, analyzer_instructions, analyzer_criteria, system_prompts["aa_system_prompt"], details_json_path, branch_code, model_parameters, False)
    
    #******STATE UPDATE*****
    redis_log.write_value(f"pending_pics_{id}", "pending_pics")

    print("waiting on pics, question asked")
    print("*"*40)
    return analyze_gen_results

def gen_restrict(state: dict, details_dict: dict, system_prompts: dict[str, str], id: str, model_parameters: dict, enforce: bool, enforcer_instructions: list[str]=[]) -> tuple[str, str, tuple[bool, str]]:
    """
    - This function generates reply with details_dict, then restricts the user. It has an optional enforce step
    - Return is: (system_reply, regen_system_reply, enforcer_results)
    
    # Some Parameters 
    1. system_prompts are the generator system_prompts and optional regenerator system prompt, keys are 
        "generator_system_prompt"
        "regenerator_system_prompt"
    2. model_parameters are parameters for models using, and are
        generator_max_tokens: val 
        generator_effort_level: val 
        enforcer_confidence_threshold: val(if using)
        regenerator_max_tokens: val(if using)
        regenerator_effort_level: val(if using)
    3. then if using enforce(set to true), include instructions for each thing to enforce, as element in list
    """

    gen_results: tuple[str, str, tuple[bool, str]] = fsb.gen(state, system_prompts, details_dict, model_parameters, enforce, enforcer_instructions)
    redis_log.write_value(f"restricted_{id}", "user_restricted")
    print("user has been answered and is now restricted") 
    print("*"*40)

    send_hil.hil_send_discord("user_restricted. needs answer", id)    
    return gen_results 



