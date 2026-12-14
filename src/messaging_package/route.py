#route import
from src.includes.branch_and_route.route import route
from src.includes.route_instructions import route_prompts as rp
from src.includes.route_instructions.route_examples import router_examples


#fsa router
def router(state: dict, id: str, channel: str, shop_info: dict, extra_route_examples: str = "") -> tuple: 

    #*****ROUTE CRITERIA & QUESTION*****
    route_fsa_criteria:dict = {
            #FSA CODES
            "s_p" : rp.service_and_prices_noul_question(shop_info),
            "b_o" : rp.business_operations_noul_question(shop_info), 
            "d" : rp.deciding_noul_question(), 
            "n_i" : rp.not_interested_noul_question(),
            "b" : rp.booking_noul_question(shop_info),
            "g_t" : rp.general_text_noul_question(),

            #NON-FSA CODES
            "c_s" : rp.custom_services_noul_question(shop_info),
            "e" : rp.esclation_noul_question(),
            "c_o" : rp.contact_owner_noul_question()
    } 

    route_fsa_question: dict = {"type": "choice", "instructions": rp.route_main_instructions(f"{router_examples(shop_info)}\n{extra_route_examples}"), "criteria": route_fsa_criteria}

    #*****ROUTE RESULT*****
    route_results: tuple = route(route_fsa_criteria, route_fsa_question, state)

    route_code: str = route_results[0]
    route_confidence: float = route_results[1]

    return (route_code, route_confidence)
