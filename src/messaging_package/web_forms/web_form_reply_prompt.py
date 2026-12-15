

def web_form_reply_system_prompt(shop_info: dict, web_form_reply_examples: str = "", additional_details: str = "") -> str:
    shop_fsa_services = shop_info.get("fsa_services")
    if(shop_fsa_services is None):
        raise ValueError("ERROR, MUST INCLUDE FSA SERVICES")

    shop_general_business_info = shop_info.get("general_business_info")
    if(shop_general_business_info is None):
        raise ValueError("ERROR, MUST INCLUDE GENERAL BUSINESS INFO")

    shop_custom_services = shop_info.get("custom_services")
    if(shop_custom_services is None):
        raise ValueError("ERROR, MUST INCLUDE CUSTOM SERVICES")

    return f"""
    # Role: 

    # Rules: 

    # Tone:

    # How to reply

    # Also:\n
    {additional_details}
    
    # Examples:
    {web_form_reply_examples}
    """
