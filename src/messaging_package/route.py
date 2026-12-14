#route import
from src.includes.branch_and_route.route import route
from src.includes.route_instructions import route_prompts as rp

#fsa router
def router(state: dict, id: str, channel: str, fsa_services: list) -> str: 
    #*****THESHOLDS*****
    route_threshold: float = 0.2

    #*****ROUTE CRITERIA & QUESTION*****
    route_fsa_criteria:dict = {
            #FSA CODES
            "s_p" : rp.service_and_prices_instructions(fsa_services),
            "b_o" : "", 
            "d" : "", 
            "n_i" : "",
            "b" : "", 
            "g_t" : "", 

            #NON-FSA CODES
            "c_s" : "",
            "e" : "", 
            "c_o" : "",

    } 
    route_fsa_question: dict = {"type": "choice", "instructions": rp.route_main_instructions(), "criteria": route_fsa_criteria}

    #*****ROUTE RESULT*****
    route_result: str = route(route_fsa_criteria, route_fsa_question, state, route_threshold)

    return route_result
