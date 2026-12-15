from src.messaging_package.web_forms.web_form_reply_prompt import web_form_reply_system_prompt
from src.includes.branch_and_route import age_functions as age


from src.messaging_package.messaging import senders as send
from src.includes.logging import reddis_log as log




def form_reply(state: dict, shop_info: dict, id: str, web_form_reply_examples: str = "", additional_prompt_details: str = ""):
    max_tokens: int = 20000
    effort_level: str = "medium"

    system_reply = age.generator(state, web_form_reply_system_prompt(shop_info), max_tokens, effort_level)
