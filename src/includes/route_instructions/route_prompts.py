
def route_main_instructions(route_examples: str) -> str: 
    return f"""" 
    # PROMPT:

    # EXAMPLES:
    {route_examples}

"""

#******FSA PROMPTS*****
def service_and_prices_noul_question(shop_info: dict) -> str: 
    
    shop_fsa_services = shop_info.get("fsa_services")
    if(shop_fsa_services is None):
        raise ValueError("ERROR, MUST INCLUDE FSA SERVICES")

    
    return f"""

    """

def business_operations_noul_question(shop_info: dict) -> str: 
    shop_general_business_info = shop_info.get("general_business_info")
    if(shop_general_business_info is None):
        raise ValueError("ERROR, MUST INCLUDE GENERAL BUSINESS INFO")

    
    return f"""
    # PROMPT
    
    """

def deciding_noul_question() -> str: 

    return """

    """

def not_interested_noul_question() -> str:

    return """

    """

def booking_noul_question(shop_info: dict) -> str:
    shop_booking_info = shop_info.get("booking_info")
    if(shop_booking_info is None):
        raise ValueError("ERROR, MUST INCLUDE BOOKING INFO")

    return f"""

    """
def general_text_noul_question() -> str:

    return """

    """


#*****NON-FSA PROMPTS*****
def custom_services_noul_question(shop_info: dict) -> str: 
    shop_custom_services = shop_info.get("customer_services")
    if(shop_custom_services is None):
        raise ValueError("ERROR, MUST INCLUDE CUSTOM SERVICES")

    return f"""

    """

def esclation_noul_question() -> str:
    return f"""

    """

def contact_owner_noul_question() -> str: 
    return f"""
    
    """





