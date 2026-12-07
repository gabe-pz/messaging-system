from src import branch_functions as bf

#S_P BRANCH
def service_and_pricing_branch(state: dict, id: str) -> str:
    s_p_analyze: list = bf.service_and_pricing_analyzer(state) 

    s_p_reply: str = bf.service_and_pricing_generator(state, s_p_analyze)

    try:
        s_p_enforce: bool = bf.service_and_pricing_enforcer(state, s_p_reply)

        print("*"*25)
        print(f"S_P Enforcer Result: {s_p_enforce}")
        print()

        if(s_p_enforce):
            s_p_reply = bf.service_and_pricing_regen(state, s_p_analyze, s_p_reply)

    except Exception as error:
        print(f"Service_Pricing ENFORCE error: {error}")


    return s_p_reply

