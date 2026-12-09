#router include
import includes.branch_and_route.route as router 
import src.instructions.router.main_route_instr as main_route_instr

#branches include
import src.branches_main.fsa_branches as fsa_branch 
import src.branches_main.booking_branch as booking_branch 
import src.branches_main.reqH_branches as reqH_branch

FSA_SERVICES: list = ["window tint", "clear paint protection film(PPF)"]

#main route of state to particular branch
def route_main(state: dict, id: str, channel: str) -> str: 
    #*****THESHOLDS*****
    main_route_threshold: float = 0.2

    #*****ROUTE CRITERIA & QUESTIONS*****
    main_route_criteria:dict = {
            "service_and_pricing" : main_route_instr.service_and_prices_instructions(FSA_SERVICES)
    } 
    main_route_question: dict = {"type": "choice", "instructions": main_route_instr.main_route_instructions(), "criteria": main_route_criteria}

    #*****DETERMINE MAIN ROUTER RESULT*****
    route_result: str = router.route(main_route_criteria, main_route_question, state, main_route_threshold)
    

    #*****DERTERMINE BRANCH*****
    system_response: str = ""
    if(route_result == "service_and_pricing"):
        system_response = fsa_branch.service_and_pricing_branch(state, id, FSA_SERVICES)


    return system_response
