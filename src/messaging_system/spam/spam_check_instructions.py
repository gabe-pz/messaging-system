

def criteria_for_spam(val: bool) -> str: 
    
    if(val):
        return """

        Below is the criteria for a message belonging to spam 

        # Criteria:
        - Anything that is trying to explicity sell a product
        """
    else: 
        return """

        Below is the criteria for a message NOT belonging to spam 

        # Criteria:
        - A message trying to collab with the business for something
        """

def spam_checker_instructions() -> str: 

    return """


    """
