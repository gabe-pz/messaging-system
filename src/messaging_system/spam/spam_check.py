from messaging_system.spam_check.spam_check_instructions import spam_checker_instructions, is_spam_noul_question
from messaging_system._includes.language_models.model_calls import decision_model_call
 

def spam_checker(user_text: str) -> bool:
    confidence_spam: float = 0.7

    spam_criteria: dict = {"spam" : is_spam_noul_question()}
    spam_question: dict = {"type": "choice", "instructions": spam_checker_instructions(), "criteria": spam_criteria}
    question: dict = {"spam" : spam_question}    

    spam_result: dict = decision_model_call(user_text, question)
   

    spam_answer: dict = spam_result["answers"]["spam"]
    category: str = spam_answer["choice"]
    confidence: float = spam_answer["confidence"]
    
    if(confidence > confidence_spam):
        return True

    return False

