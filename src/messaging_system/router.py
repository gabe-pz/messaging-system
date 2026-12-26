from messaging_system._includes.language_models.model_calls import decision_model_call
import json

def router(state: dict, id: str, channel: str, router_criteria_questions: dict[str, str], router_instructions: str) -> tuple: 
    """
    1. route_criteria_questions have keys/values as such:
        key -> branch code 
        value for key -> question to ask router for branch 
        i.e "s_p": "Does this state belong in the service and pricing branch"
    2. route_instructions are the explicit instructions to have the router read when deciding which branch the state belongs to
    3. return is (category code, routers confidence for that code)
    4. categories are -> s_p, b_o, d, n_i, b, g_t, closing_statement, c_s, e, c_o
    """
    #*****ROUTE CRITERIA & QUESTION*****
    route_criteria: dict = {
            #FSA CODES
            "s_p" : router_criteria_questions["s_p"],
            "b_o" : router_criteria_questions["b_o"],
            "d" : router_criteria_questions["d"],
            "n_i" : router_criteria_questions["n_i"],
            "b" : router_criteria_questions["b"],
            "g_t" : router_criteria_questions["g_t"],
            "closing_statement": router_criteria_questions["closing_statement"],

            #NON-FSA CODES
            "c_s" : router_criteria_questions["c_s"],
            "e" : router_criteria_questions["e"],
            "c_o" : router_criteria_questions["c_o"]
    } 

    route_question: dict = {"type": "choice", "instructions": router_instructions, "criteria": route_criteria}
    
    #*****STATE AND QUESTION*****
    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":")) 
    question: dict = {"route": route_question}
    
    #*****ROUTE AND GET RESULT*****
    route_result: dict = decision_model_call(state_as_text, question)
    
    #*****EXTRACT RESULTS*****
    route_answer: dict = route_result["answers"]["route"]
    category: str = route_answer["choice"]
    confidence: float = route_answer["confidence"]

    #return results
    return (category, confidence)

def restricted_router(state: dict, id: str, channel: str, restricted_router_criteria_questions: dict[str, str], restricted_router_instructions: str) -> tuple: 
    """
    1. restricted_router_criteria_questions have keys/values as such:
        key -> branch code 
        value for key -> question to ask router for branch 
    2. restricted_route_instructions are the explicit instructions to have the router read when deciding which branch the state belongs to
    3. return is (category code, routers confidence for that code)
    4. categories are -> s_p, b_o, or g_t
    """
    #*****ROUTE CRITERIA & QUESTION*****
    restriced_route_criteria: dict = {
            #FSA CODES
            "s_p" : restricted_router_criteria_questions["s_p"],
            "b_o" : restricted_router_criteria_questions["b_o"],
            "g_t" : restricted_router_criteria_questions["g_t"],
    } 

    route_question: dict = {"type": "choice", "instructions": restricted_router_instructions, "criteria": restriced_route_criteria}
    
    #*****STATE AND QUESTION*****
    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":")) 
    question: dict = {"route": route_question}
    
    #*****ROUTE AND GET RESULT*****
    route_result: dict = decision_model_call(state_as_text, question)
    
    #*****EXTRACT RESULTS*****
    route_answer: dict = route_result["answers"]["route"]
    category: str = route_answer["choice"]
    confidence: float = route_answer["confidence"]

    #return results
    return (category, confidence)
