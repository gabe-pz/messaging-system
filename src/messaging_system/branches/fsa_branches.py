from messaging_system._includes.log_tools import redis_log
from messaging_system._includes.language_models import branch_functions as bf 

from messaging_system.hils import send_hil
import json


def analyze_gen_enforce(state: dict, analyzer_instructions: dict[str, str], analyzer_criteria: dict[str, dict[str, str]],
                        system_prompts: dict[str, str], enforcer_instructions: list[str], details_json_path: str, branch_code: str,
                        model_parameters: dict, check: bool, id:str="") -> tuple[str, list[str], str, tuple[bool, str]]:
    """
    - This function analyzes the state and produces the details needed for a response, it then sends the state and details it outputted to the generator and then enforcers rules on response as defined in the 
      enforcer instructions. Also has ability to apply a checker step if desired
    - Return is (system_reply, analyzer_codes, regen_system_reply, enforcer_results) 

    # Some Parameters
    1. analyzer_instructions has keys of the service codes in the format of 
        key -> service_code_i 
       with values of the question to jev, to determine whether or not the state correponds to that service the code repersents, i.e 
        value -> "Does the current state belong to {service}"
    2. analyzer_criteria has the same keys of that for analyzer_instructions but the values are a dict, with the keys of 
        key -> "true" OR "false""
       and values explaining to jev, what it means for the particular service code asking about to correponds to either true or false, i.e 
        value -> "The state is to be corresponing to {service} if ..." OR "The state does not correponds to any of the following things...."
    3. system_prompts are the prompts for the generator step, and potential regenerator step, the keys are the following
        keys -> "generator_system_prompt" OR "regenerator_system_prompt"
    4. enforcer_instructions is a list of instructions to ask jev, to determine whether or not the state violates a rule as asking in instructions
    5. details json path is the path to the json file, that has the service codes for each service
    6. branch code is the code for the current branch calling function from, i.e, s_p, c_s, etc 
    7. model_parameters are the parameters for the models that call in this function, have keys and values of 
        analyzer_confidence_threshold: val 
        generator_max_tokens: val 
        generator_effort_level: val 
        enforcer_confidence_threshold: val 
        regenerator_max_tokens: val
        regenerator_effort_level: val
       if not specified, then will fall back to set defaul values for each
    """
    #*****Model Parameters*****
    analyzer_confidence_threshold: float = model_parameters.get("analyzer_confidence_threshold") or 0.6 
    enforcer_confidence_threshold: float = model_parameters.get("enforcer_confidence_threshold") or 0.6 
    generator_max_tokens: int = model_parameters.get("generator_max_tokens") or 18000
    generator_effort_level: str = model_parameters.get("generator_effort_level") or "medium"

    
    #*****PREP*****
    state_as_str: str = json.dumps(state, ensure_ascii=False)
    with open(details_json_path, "r") as details_file:
        details_dict: dict = json.load(details_file)
        
    #*****ANALYZE*****
    analyzer_results: tuple[str, list[str]] = bf.analyze(state_as_str, analyzer_instructions, analyzer_criteria, branch_code, details_dict, analyzer_confidence_threshold)

    #results
    analyzer_details: str = analyzer_results[0]
    analyzer_codes: list[str] = analyzer_results[1]
    analyzer_codes_readable: str = ",".join(analyzer_codes)
    print(f"Analyzer codes: {analyzer_codes_readable}")

    #*****CHECKER STEP*****
    if(check):
        check_details: bool = bf.check_info(id, state_as_str, analyzer_details)
        print(f"Checker Result: {check_details}")

        if(check_details):
            redis_log.write_value(f"checker_restricted_{id}", "checker_restricted")
            send_hil.dev_send_discord("checker_restricted", id)

            return ("checker_restricted", analyzer_codes, "", (False, ""))

    #******GENERATOR******
    generator_system_prompt: str = system_prompts["generator_system_prompt"]
    generator_results: tuple = bf.generator(state_as_str, generator_system_prompt, generator_max_tokens, generator_effort_level, analyzer_details)
    system_reply: str = generator_results[0]
    bf.log_generator_output(generator_results)

    #******ENFORCER*****
    enforcer_results: tuple[bool, str] = bf.enforcer(state_as_str, system_reply, enforcer_instructions, enforcer_confidence_threshold) 
    print(f"Enforcer Result: {enforcer_results[0]}")
    
    if(enforcer_results[0]):
        violation_reason: str = enforcer_results[1]
        print(f"Violation Result: {violation_reason}")

        #*****REGENERATE*****
        regenerator_max_tokens: int = model_parameters.get("regenerator_max_tokens") or 32000
        regenerator_effort_level: str = model_parameters.get("regenerator_effort_level") or "high"
        regenerator_system_prompt: str = system_prompts["regenerator_system_prompt"]
        regenerator_results: tuple[str, str, str, float, int, int] = bf.generator(state_as_str, regenerator_system_prompt, 
                regenerator_max_tokens, regenerator_effort_level, analyzer_details, system_reply, violation_reason)
  
        regen_system_reply: str = regenerator_results[0]
        bf.log_generator_output(regenerator_results)
        print("*"*40)
        return (system_reply, analyzer_codes, regen_system_reply, enforcer_results) 

    print("*"*40) 
    return (system_reply, analyzer_codes, "", (False, "")) 

def gen(state: dict, system_prompts: dict[str, str], details_dict: dict, model_parameters: dict, enforce: bool, enforcer_instructions: list[str]=[]) -> tuple[str, str, tuple[bool, str]]:
    """
    - This function sends the state to the generator with some given details(details_dict), with an optional enforce step
    - Return is: (system_reply, regen_system_reply, enforcer_results)

    # Some parameters
    1. The system prompts dict have the keys and values as such 
        generator_system_prompt: system prompt for generator
        regenerator_system_prompt: system_prompt for generator
    2. The regenerator_system_prompt is only needed if using enforce 
    3. In the case using enforce step, also want to pass in a list of enforcer instructions, where each element if instructions to jev about the state to determine whether or not it 
       violates some rule specified
    4. Model parameters are the parameters can set for the models using in this function, which have the keys and values of:
        generator_max_tokens: val 
        generator_effort_level: val 
        enforcer_confidence_threshold: val (if using)
        regenerator_max_tokens: val (if using)
        regenerator_effort_level: val (if using)
       if not specified, then will fall back to set defaul values for each
    """
    #*****MODEL PARAMETERS***** 
    generator_max_tokens: int = model_parameters.get("generator_max_tokens") or 18000
    generator_effort_level: str = model_parameters.get("generator_effort_level") or "medium" 
    
    #*****PREP*****
    state_as_str: str = json.dumps(state, ensure_ascii=False)
    details_str: str = json.dumps(details_dict, ensure_ascii=False) 

    #******GENERATOR******
    generator_system_prompt: str = system_prompts["generator_system_prompt"]
    generator_results: tuple[str, str, str, float, int, int] = bf.generator(state_as_str, generator_system_prompt, generator_max_tokens, generator_effort_level, details_str)
    system_reply: str = generator_results[0]
    bf.log_generator_output(generator_results)

    #******ENFORCER*****
    if(enforce):
        enforcer_confidence_threshold: float = model_parameters.get("enforcer_confidence_threshold") or 0.6 
        enforcer_results: tuple[bool, str] = bf.enforcer(state_as_str, system_reply, enforcer_instructions, enforcer_confidence_threshold) 
        print(f"Enforcer Result: {enforcer_results[0]}")

        if(enforcer_results[0]):
            violation_reason: str = enforcer_results[1]
            print(f"Violation Result: {violation_reason}")
            
            #*****REGENERATE*****
            regenerator_system_prompt: str = system_prompts["regenerator_system_prompt"]
            regenerator_max_tokens: int = model_parameters.get("regenerator_max_tokens") or 32000
            regenerator_effort_level: str = model_parameters.get("regenerator_effort_level") or "high"
            regenerator_results: tuple = bf.generator(state_as_str, regenerator_system_prompt, 
                    regenerator_max_tokens, regenerator_effort_level, details_str, system_reply, violation_reason)
            
            regen_system_reply: str = regenerator_results[0]
            bf.log_generator_output(regenerator_results)
            print("*"*40)

            return (system_reply, regen_system_reply, enforcer_results)

    print("*"*40) 
    return (system_reply, "", (False, ""))

def analyze_gen(state: dict, analyzer_instructions: dict[str, str], analyzer_criteria: dict[str, dict[str, str]],
                system_prompt: str, details_json_path: str, branch_code: str,
                model_parameters: dict, check: bool, id: str ="") -> tuple[str, list[str]]:
    """
    - This function analyzes the state and produces the details needed for a generated response, it then sensds the state and details outputted into generator to produce reply. It 
      also has an optional checker step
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
    3. system prompt is the one for single generator step
    4. branch code is the code using to specify the branch in(routers output)
    5. model_parameters are the parameters for the models that call in this function, have keys and values of 
        analyzer_confidence_threshold: val 
        generator_max_tokens: val 
        generator_effort_level: val 
       if not specified, then will fall back to set defaul values for each
    """
    #*****Model Parameters*****
    analyzer_confidence_threshold: float = model_parameters.get("analyzer_confidence_threshold") or 0.6 
    generator_max_tokens: int = model_parameters.get("generator_max_tokens") or 18000
    generator_effort_level: str = model_parameters.get("generator_effort_level") or "medium"
    
    #*****PREP*****
    state_as_str: str = json.dumps(state, ensure_ascii=False)
    with open(details_json_path, "r") as details_file:
        details_dict: dict = json.load(details_file)
        
    #*****ANALYZE*****
    analyzer_results: tuple[str, list[str]] = bf.analyze(state_as_str, analyzer_instructions, analyzer_criteria, branch_code, details_dict, analyzer_confidence_threshold)

    #results
    analyzer_details: str = analyzer_results[0]
    analyzer_codes: list[str] = analyzer_results[1]
    analyzer_codes_readable: str = ",".join(analyzer_codes)
    print(f"Analyzer codes: {analyzer_codes_readable}")

    #*****CHECKER STEP*****
    if(check):
        check_details: bool = bf.check_info(id, state_as_str, analyzer_details)
        print(f"Checker Result: {check_details}")
        if(check_details):
            redis_log.write_value(f"checker_restricted_{id}", "checker_restricted")
            send_hil.dev_send_discord("checker_restricted", id)

            return ("checker_restricted", analyzer_codes)

    #******GENERATOR******
    generator_results: tuple = bf.generator(state_as_str, system_prompt, generator_max_tokens, generator_effort_level, analyzer_details)
    system_reply: str = generator_results[0]
    bf.log_generator_output(generator_results)

    print("*"*40) 
    return (system_reply, analyzer_codes)


