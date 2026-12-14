
#examples for s_p
vinyl_wrap_examples = """

"""
colored_ppf_examples = """

"""
ppf_examples = """

"""
ceramic_coating_examples = """

"""
window_tint_examples = """

"""
def s_p_examples(shop_info: dict) -> str:
    shop_fsa_services = shop_info.get("fsa_services")
    if(shop_fsa_services is None):
        raise ValueError("ERROR, MUST INCLUDE FSA SERVICES")

    examples: str = "" 
    for shop_fsa_service in shop_fsa_services: 
        if(shop_fsa_service == "vinyl_wrap"):
            examples += f"{vinyl_wrap_examples}\n"
        elif(shop_fsa_service == "colored_ppf"):
            examples += f"{colored_ppf_examples}\n"
        elif(shop_fsa_service == "ppf"): 
            examples += f"{ppf_examples}\n"
        elif(shop_fsa_service == "ceramic_coating"):
            examples += f"{ceramic_coating_examples}\n"
        elif(shop_fsa_service == "window_tint"):
            examples += f"{window_tint_examples}\n"
        else: 
            print(f"dont have examples for {shop_fsa_service}")
            examples += ""

    return examples
    




def router_examples(shop_info: dict) -> str:
    return f"""

    # Examples: 
    {s_p_examples(shop_info)}
    
    \n
    """
