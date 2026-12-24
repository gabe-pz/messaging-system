from messaging_system.spam.spam_check_instructions import spam_checker_instructions, criteria_for_spam
from messaging_system._includes.language_models.model_calls import decision_model_call
 

def spam_checker(user_text: str) -> bool:
    confidence_spam: float = 0.7

    spam_criteria: dict = {
            "true" : criteria_for_spam(True), 
            "false": criteria_for_spam(False)
    }

    spam_question: dict = {"type": "noul", "instructions": spam_checker_instructions(), "criteria": spam_criteria}
    spam_noul_question: dict = {"spam" : spam_question}    

    spam_result: dict = decision_model_call(user_text, spam_noul_question)
   

    spam_confidence: float = spam_result["answers"]["spam"]["noul"]
    
    if(spam_confidence > confidence_spam):
        return True

    return False

