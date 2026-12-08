import includes.language_models.model_calls as model_call

import json, requests

ROUTER_MODEL: str = "typesafe/jev-1.13"

def route(route_criteria: dict, route_question: dict, state: dict, confidence_threshold: float) -> str:
    
    # route_question: dict = {"type": "choice", "instructions": route_instructions+"\n"+re.route_exs(), "criteria": route_criteria}
    
    #create question and state
    questions: dict = {"route": route_question}
    state_as_text: str = json.dumps(state, ensure_ascii=False, separators=(",", ":")) 
    route_result: dict = model_call.decision_model_call(state_as_text, questions)
    
    #extract results
    route_answer: dict = route_result["answers"]["route"]
    category: str = route_answer["choice"]
    confidence: float = route_answer["confidence"]

    if(confidence > confidence_threshold):
        return category

    return "not sure"
