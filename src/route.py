#route import
from includes.branch_and_route.route import route

#route instructions import
import src.instructions.route_main_instructions as route_main_instructions

#branches import
from src.branches_fsa.s_p_branch import service_and_pricing_branch

#fsa services list
FSA_SERVICES: list = ["window tint", "clear paint protection film(PPF)"]



#fsa router
def route_main(state: dict, id: str, channel: str) -> str: 
    #*****THESHOLDS*****
    route_fsa_threshold: float = 0.2

    #*****ROUTE CRITERIA & QUESTIONS*****
    route_fsa_criteria:dict = {
            "service_and_pricing" : route_main_instructions.service_and_prices_instructions(FSA_SERVICES)
    } 
    route_fsa_question: dict = {"type": "choice", "instructions": route_main_instructions.route_main_instructions(), "criteria": route_fsa_criteria}

    #*****DETERMINE MAIN ROUTER RESULT*****
    route_result: str = route(route_fsa_criteria, route_fsa_question, state, route_fsa_threshold)
    

    #*****DERTERMINE BRANCH*****
    system_response: str = ""
    if(route_result == "service_and_pricing"):
        system_response = service_and_pricing_branch(state, id, FSA_SERVICES)


    return system_response
