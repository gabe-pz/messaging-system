




#main route function
def route(state: dict) -> str:
    ROUTER_MODEL: str = "typesafe/jev-1.13"
    CONFIDENCE_THRESHOLD: float = 0.1
    
    #*****CRITERIA DEFINED FOR ROUTING*****
    route_criteria: dict[str, str] = {
            "service_and_pricing": routeIn.service_and_prices_instructions(), 
    }

    #define the instructions for routing and the main question 
    route_instructions: str = "Which category does the customers current message belong to? Read the message history first and interpret the current message in light of it (short replies like 'yes' or 'that one' continue the prior topic); classify the current message, using the history for context."
    route_question: dict = {"type": "choice", "instructions": route_instructions+"\n"+re.route_exs(), "criteria": route_criteria}

    #setup the request
    headers: dict = {"Authorization": f"Bearer {OPENROUTER_API_KEY}", "Content-Type": "application/json"}
    questions: dict = {"route": route_question}
    payload: dict = {"model": ROUTER_MODEL, "state": state, "questions": questions}

    #send the request with error handling
    response = requests.post(DECISIONS_URL, headers=headers, json=payload, timeout=10)
    response.raise_for_status()

    #extract response
    result: dict = response.json()
    route_answer: dict = result["answers"]["route"]
    category: str = route_answer["choice"]
    confidence: float = route_answer["confidence"]

    if(confidence < CONFIDENCE_THRESHOLD):
        return "general_text"

    return category
