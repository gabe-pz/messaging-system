#route and branches import 
import src.branches_fsa.fsa_branches as fsa_branches
from includes.branch_and_route.route import route

#route instructions import
import src.instructions.route.route_fsa_instructions as route_fsa_instructions

#fsa services list
FSA_SERVICES: list = ["window tint", "clear paint protection film(PPF)"]


#fsa or non-fsa router
def route_main():
    pass

#fsa router
def route_fsa(state: dict, id: str, channel: str) -> str: 
    #*****THESHOLDS*****
    route_fsa_threshold: float = 0.2

    #*****ROUTE CRITERIA & QUESTIONS*****
    route_fsa_criteria:dict = {
            "service_and_pricing" : route_fsa_instructions.service_and_prices_instructions(FSA_SERVICES)
    } 
    route_fsa_question: dict = {"type": "choice", "instructions": route_fsa_instructions.route_fsa_instructions(), "criteria": route_fsa_criteria}

    #*****DETERMINE MAIN ROUTER RESULT*****
    route_result: str = route(route_fsa_criteria, route_fsa_question, state, route_fsa_threshold)
    

    #*****DERTERMINE BRANCH*****
    system_response: str = ""
    if(route_result == "service_and_pricing"):
        system_response = fsa_branches.service_and_pricing_branch(state, id, FSA_SERVICES)


    return system_response

#non fsa router
def route_non_fsa():
    pass
