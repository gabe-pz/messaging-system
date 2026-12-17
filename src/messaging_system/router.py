from messaging_system._includes.language_models.model_calls import decision_model_call
import json

def router(state: dict, id: str, channel: str, route_criteria_questions: dict, route_instructions: str) -> tuple: 
     
    #*****ROUTE CRITERIA & QUESTION*****
    route_criteria: dict = {
            #FSA CODES
            "s_p" : route_criteria_questions["s_p"],
            "b_o" : route_criteria_questions["b_o"],
            "d" : route_criteria_questions["d"],
            "n_i" : route_criteria_questions["n_i"],
            "b" : route_criteria_questions["b"],
            "g_t" : route_criteria_questions["g_t"],

            #NON-FSA CODES
            "c_s" : route_criteria_questions["c_s"],
            "e" : route_criteria_questions["e"],
            "c_o" : route_criteria_questions["c_o"]
    } 

    route_question: dict = {"type": "choice", "instructions": route_instructions, "criteria": route_criteria}
    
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
