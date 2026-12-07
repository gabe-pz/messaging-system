from src.prompts.router import router_instructions as routeIn
from src.prompts.router import router_exs as  routeEx
from src import branches 

#route to state to particular branch
def route_main(state: dict, id: str, channel: str) -> str:
     
    #*****ROUTE*****
    route_result: str = route(state)

    if(route_result == "service_and_pricing"):
        system_response: str = branches.

