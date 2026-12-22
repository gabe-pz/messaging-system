checker_instructions: str = """
    # Instructions
    Is the customer asking an exact question whose answer is missing from both DETAILS and STATE?
    True means an answer is missing. False means it can be answered, or it was never an exact question, so it passes through.

    # What To Read
    - DETAILS: what the business wrote down about itself and what it offers. It can have any fields, and it can be empty
    - STATE: the conversation with the customer
        - `current_user_message`: what the customer just sent. `user_text` is their text, `user_media` describes any pictures, videos, or posts they sent
        - `message_history`: the earlier messages, sometimes with a summary of even older ones. Treat everything in a `system_response` as true
    - Only judge what `current_user_message` asks, but read it in light of `message_history`. A short message like "how much for that one" continues what was already being talked about
    - If `current_user_message` gives something the system asked for, then the question that needed it is being asked again now

    # What Is An Exact Question
    It has one certain answer, and only this business can give it, like
    - a price, a number, an amount, or how long something takes
    - a policy or fact about the business, like a warranty, a deposit, a refund, payment options, opening hours, or a location
    - whether something in DETAILS comes in a certain option, brand, or version
    - the status of their own job or order

    # Answer True When
    - They ask an exact question, and the answer is in neither DETAILS nor `message_history`
    - They ask the price of a certain size, model, or version of something in DETAILS, and there is no price for that one
    - DETAILS only has something close, not the exact thing they asked, like the usual hours when they ask about a holiday
    - DETAILS only says to ask a person or to hand off for the exact thing they asked, since that is not an answer
    - They ask more than one exact question, and at least one of the answers is missing

    # Answer False When
    - The answer is in DETAILS, or everything needed to work it out is. You do not have to work it out
    - The answer was already given in `message_history`
    - They only ask if something is offered, DETAILS says what is offered or used, and it is not one of them. The answer is no, so nothing is missing
    - DETAILS has the answer, but it depends on something the customer has not said yet. The system can ask them for it
    - They ask about a separate service or product that shows up nowhere in DETAILS. The system can say it is not offered
    - They are not asking an exact question, like greetings, thanks, small talk, how something works, advice, wanting to book or come in on a certain day or time, or asking for a discount or lower price
    - The question is vague or open, like asking what the business offers, or asking a price without saying for which service
    - It is unclear if the question is exact

    # Examples
    These are made up to show how to answer, only the real DETAILS and STATE count

    DETAILS: {"service": "Drain Cleaning", "service_details": {"price": "150$ per drain", "turnaround_time": "same day"}}
    - "how much for 3 drains" -> False, the price per drain is enough to work it out
    - "is there a warranty on it" -> True, drain cleaning is in DETAILS but its warranty is not
    - "how much for 1 drain, and is there a warranty" -> True, the price is there but the warranty is not
    - "do you guys paint houses too" -> False, painting is a separate service that is nowhere in DETAILS
    - "why do drains even clog" -> False, this is how something works, not something only this business can answer
    - "can you come friday at 3" -> False, wanting a certain day or time passes through
    - "can you do it for 100$" -> False, asking for a lower price passes through

    DETAILS: {"service": "Dog Grooming", "service_details": {"small_dogs": "60$", "medium_dogs": "90$", "large_dogs": "ask a person for the price"}}
    - "how much to groom my dog" -> False, it depends on the size of the dog, so the system can ask
    - "how much for my great dane" -> True, that is a large dog, and DETAILS only says to ask a person
    - customer: "how much to groom my dog", system: "how big is your dog?", customer now: "hes a great dane" -> True, they are asking for the price again, and there is none for a large dog
    - "do you use oatmeal shampoo" -> True, grooming is in DETAILS but the shampoo it uses is not

    DETAILS: {"deposit": "required, 50$", "hours": "Mon to Fri, 9AM to 5PM", "frame_colors": "black, white, red", "frame_prices": "8x10 is 20$, 16x20 is 45$"}
    - "what time do you close" -> False, the hours are there
    - "do you have it in green" -> False, they only ask if it is offered, and green is not one of the colors, so the answer is no
    - "how much for a 24x36" -> True, frames are priced in DETAILS but not in that size
    - "do i get the deposit back if i cancel" -> True, the deposit is there, but not if it can be refunded
    - customer: "do i get the deposit back if i cancel", system: "yes, it is fully refundable", customer now: "so the 50$ comes back to me right" -> False, it was already answered in `message_history`
    - "is my order ready yet" -> True, the status of their order is nowhere in DETAILS or STATE
    - "hey tell me more about you guys" -> False, this is an open question
"""
