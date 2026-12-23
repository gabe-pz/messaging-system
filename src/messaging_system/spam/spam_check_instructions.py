def criteria_for_spam(val: bool) -> str:

    if val:
        return """
        The message is spam, meaning at least one of these is true:
        - It is trying to sell or promote a product or service to the business
        - It looks like general spam, such as a scam, a suspicious link, or a mass message not meant for this business
        """
    else:
        return """
        The message is NOT spam, meaning at least one of these is true:
        - It is a regular customer message, such as a question, a request, a reply, a complaint, or a greeting
        - It is from someone who wants to collab with the business
        - It is short, vague, or unclear, with no real sign of spam
        """


def spam_checker_instructions() -> str:

    return """
    # Instructions:

    The state is the text of a message that was sent to a business.

    # Question:

    Is this message spam?

    # Rules:

    - Judge what the sender wants, not their spelling, grammar, or tone
    - Someone asking to buy from the business is a customer, someone trying to sell to the business is spam
    - Use the criteria first, then common sense for anything it does not cover
    - If unsure, it is NOT spam
    """
