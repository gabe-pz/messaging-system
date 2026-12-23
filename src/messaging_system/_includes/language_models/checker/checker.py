from messaging_system._includes.language_models.checker.checker_instructions import checker_instructions
from messaging_system._includes.language_models.model_calls import decision_model_call

CHECKER_VALUE_THRESHOLD: float = 0.7

def check_info(id: str, state: str, details: str) -> bool: 
    checker_question: dict = {"lacks_details" : {"type": "noul", "instructions": checker_instructions}}

    checker_result: dict = decision_model_call(state, checker_question)

    checker_value: float = checker_result["answers"]["lacks_details"]["noul"]

    if(checker_value > CHECKER_VALUE_THRESHOLD):
        return True

    return False

