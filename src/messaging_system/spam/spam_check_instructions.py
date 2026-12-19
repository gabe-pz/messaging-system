

def criteria_for_spam(val: bool) -> str: 
    
    if(val):
        return """

        Below is the criteria for a message belonging to spam 

        # Criteria:
        - Anything that is trying to explicity sell a product 
        - General looing spam messages
        """
    else: 
        return """

        Below is the criteria for a message NOT belonging to spam 

        # Criteria:
        - A message trying to collab with the business for something
        - Regular messages for customers 
        """

def spam_checker_instructions() -> str: 

    return """
    Determine if for the current state, it is spam or not, use the criteria to see what is defined by it explicity, but also use base inference

    """
