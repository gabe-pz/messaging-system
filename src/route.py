import includes.branch_and_route.route as router 
import src.instructions.router.route_instr as route_instructions 

import src.branches as branch

#main route of state to particular branch
def route_main(state: dict, id: str, channel: str) -> str: 
    #*****THESHOLDS*****
    main_route_threshold: float = 0.2

    #*****ROUTE CRITERIA & QUESTIONS*****
    main_route_criteria:dict = {
            "service_and_pricing" : route_instructions.service_and_prices_instructions()
    } 
    main_route_question: dict = {"type": "choice", "instructions": route_instructions.main_route_instructions(), "criteria": main_route_criteria}

    #*****DETERMINE MAIN ROUTER RESULT*****
    route_result: str = router.route(main_route_criteria, main_route_question, state, main_route_threshold)
    

    #*****DERTERMINE BRANCH*****
    system_response: str = ""
    if(route_result == "service_and_pricing"):
        system_response = branch.service_and_pricing_branch(state, id)


    return system_response
