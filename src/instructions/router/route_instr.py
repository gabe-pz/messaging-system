import src.examples.router.main_route_exs as main_route_examples

def main_route_instructions() -> str: 
    return f"""" 
    # Instructions
    Which category does the customers current message belong to? read the message history first and interpret the current message in light of it (short replies like 'yes' or 'that one' continue the prior topic) 
    classify the current message, using the history for context.

    # Examples
    {main_route_examples.main_route_exs()}

"""

def service_and_prices_instructions() -> str: 
    return """
    The customer is asking about a service or its price. That covers:
    - any service the shop offers (window tint, vinyl wrap, clear PPF, colored PPF, windshield PPF, ceramic coating, paint correction, caliper wraps, starlight headliner), including its price, a quote, an estimate, specs, coverage, shades, star counts, warranty, turnaround time, or how long the job takes
    - any vague request for a price or a start, like "how much", "can I get an estimate", "get started", or a booking request that names no service yet, like "can I book an appointment" or "can I get on the schedule"
"""
