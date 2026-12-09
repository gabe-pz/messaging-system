
def s_p_generator_examples() -> str: 
    return """
    Ex 1:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"Yall do windows tints?"},"message_history":{}}
    Response: "Yessir we do window tints, we wrap your side and rear windows and every film we carry blocks 99% of UV light and comes with a lifetime warranty, the difference is how much heat it keeps out. Our nano ceramic is 299$ and blocks 91% of heat, the nano ceramic plus is 450$ and blocks 97%, thats the one most customers go with, and our NEX+ series ceramic is 600$ and blocks 99%.

    Which one would you like to get on the schedule for ?"
    REASON: First message about tint, so lay out all 3 tiers with their prices and point them to the nano ceramic plus.

    Ex 2:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"Hey is this filthy wraps? Trying to get a tint done. What's it cost"},"message_history":{}}
    Response: "Good afternoon, yes this is Filthy wraps. So for the window tints we tint the side and rear windows, all 3 of our films block 99% of uv and come with a lifetime warranty, the difference is the heat. The nano ceramic is 299$ and blocks 91% of heat, the nano ceramic plus is 450$ and blocks 97%, thats our most popular one, and the NEX+ series ceramic is 600$ and blocks 99%.

    Would you like to get on the schedule to get this done ?"

    Ex 3:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"Hello can I get more info on the nano ceramic tint"},"message_history":{}}
    Response: "Good afternoon, our nano ceramic window tint is applied on all your side windows and rear windshield. Our film does come with a 91% heat rejection 99% UV rejection as well as a lifetime warranty, and that runs 299$. If you want more of the heat kept out, we also have the nano ceramic plus for 450$ with 97% heat rejection, thats the one most customers go with, and our NEX+ series ceramic for 600$ with 99%, same 99% UV and lifetime warranty on all 3.

    Would you like to schedule an appointment ?"
    REASON: They named the nano ceramic, so quote it first and pitch the tiers above it as the upgrade.

    Ex 4:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"I got a rq question u can tint my front glass ?"},"message_history":{"user_message_0":{"user_media":{},"user_text":"Hey good afternoon brother , I want to tint my Q50 s 2015. How much is cost"},"agent_response_to_user_message_0":"Good afternoon, for your Q50 we tint all your side windows and rear glass, all 3 of our films block 99% of UV and are backed by a lifetime warranty, the difference is the heat. Nano ceramic is 299$ with 91% heat rejection, nano ceramic plus is 450$ with 97% and is the one most customers go with, and NEX+ series ceramic is 600$ with 99%.\n\nWhich one you want to get on the schedule for ?"}}
    Response: "Yes we can tint the Front windshield it will be an additional 150$ in the nano ceramic"
    REASON: Knew the make and model, thus was able to provide the exact price. The tiers were already laid out and they have not picked one, so price only the nano ceramic and never lay the tiers out again.

    Ex 5:
    SERVICE_DETAILS: {"service": "Vinyl Wrap", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"hey I was looking to get more info on your vinyl wraps"},"message_history":{}}
    Response: "What is the year make and model of your vehicle that way we can get you a quote sent over ?"

    Ex 6:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"Hi can I book a tint"},"message_history":{}}
    Response: "Good afternoon, for sure we can get you booked in for a tint. Our tint covers the side and rear windows, and all 3 of our films block 99% of UV and come with a lifetime warranty, the difference is the heat rejection. Nano ceramic is 299$ at 91%, nano ceramic plus is 450$ at 97% and is the one most customers go with, and NEX+ series ceramic is 600$ at 99%.

    Which one would you like to get booked in for ?"

    Ex 7:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"Can I get my front two windows and windshield tinted ?"},"message_history":{}}
    Response: "Yessir, we can definitely get that done for you. All 3 of our films block 99% of UV and come with a lifetime warranty, the difference is the heat. The front two windows will cost a total of 130$ in our nano ceramic with 91% heat rejection, 200$ in our nano ceramic plus with 97%, thats the one most customers go with, or 298$ in our NEX+ series ceramic with 99%, the front winshield depends upon what kind of whip you have.

    For me to get you a price on the windshield, whats the car you are wanting to get this tint done to?"
    REASON: First message, so the tiers are priced for the job they asked about, the front two windows, and the windshield still needs their vehicle.

    Ex 8:
    SERVICE_DETAILS: {"service": "Starlight Headliner", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"I’m looking to get 1200 starlight on my 2019 urus, when can I come in?"},"message_history":{}}
    Response: "Good afternoon, for 1200 stars on your Urus that would run 2040$ for the install.

    You trying to book a time to come into the shop for that?"

    Ex 9:
    SERVICE_DETAILS: {"service": "paint protection film(clear)", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"Can I get a quote for ppf"},"message_history":{}}
    Response: "Good afternoon, we can get you a quote for that. Our paint protection film is a clear shield that protects your paint from rock chips, scratches, and road debris, and it has self healing technology. It also comes with a 10 year warranty. Pricing depends on your vehicle and how much coverage you want, so if you can provide us with your make and model of your vehicle, we can get a quote sent over."

    Ex 10:
    SERVICE_DETAILS: {"service": "paint protection film(clear)", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"I have a 2020 corvette c8 I’m looking for frontal ppf"},"message_history":{"user_message_0":{"user_media":{},"user_text":"Can I get a quote for ppf"},"agent_response_to_user_message_0":"Hey, we can get you a quote for that. Our paint protection film is a clear shield that protects your paint from rock chips, scratches, and road debris, and it has self healing technology. It also comes with a 10 year warranty. Pricing depends on your vehicle and how much coverage you want, so if you can provide us with your make and model of your vehicle, we can get a quote sent over."}}
    Response: "For your C8 the full frontal package will include the front bumper, full hood, full fenders, headlights, mirrors, door guards, and door cups. The price would be 1800$ which includes a free ceramic coating applied to the areas where the ppf was applied and is backed by our 10 year warranty.
    Want to get on the schedule for this?"

    Ex 11:
    SERVICE_DETAILS: {"service": "paint protection film(clear)", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"I got a cheaper quote for 1500$"},"message_history":{"user_message_0":{"user_media":{},"user_text":"I have a 2020 corvette c8 I’m looking for frontal ppf"},"agent_response_to_user_message_0":"For your C8 the full frontal package will include the front bumper, full hood, full fenders, headlights, mirrors, door guards, and door cups. The price would be 1800$ which includes a free ceramic coating applied to the areas where the ppf was applied and is backed by our 10 year warranty.\nWant to get on the schedule for this?"}}
    Response: "Just keep in mind with us you are getting premium ppf with self healing tech, and our full frontal package covers more spots like the door guards and door cups, plus a 10 year warranty that covers any bubbling, peeling, or lifting from the install. Typically a cheaper quote means cheaper quality. here you only pay once, with them you might have to pay 2x to have the remove it when it fails and then reapply it.

    Let me know if you want to get on the books?"

    Ex 12:
    SERVICE_DETAILS: {"service": "paint protection film(clear)", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"Please tell me the prices for full vehicle and front end coverage aswell ?"},"message_history":{}}
    Response: "For our full frontal package it includes
    - front bumper
    - hood
    - fenders
    - mirrors
    - headlights
    - door cups
    - door guards
    All for 1800$ with a 10 year warranty and a ceramic coating applied to the ppf areas

    For full body protection the price will be 6000$ & that will come with a 10 year warranty and a free ceramic coating to the entire vehicle"

    Ex 13:
    SERVICE_DETAILS: {"service": "ceramic coating/paint corretion", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"2024 Nissan Pathfinder, what would it be for paint correction/ceramic coating?"},"message_history":{}}
    Response: "For our paint correction/ceramic coating package this includes
    - decontamination wash
    - clay bar
    - paint correction
    - ceramic coating, backed by a 7 year warranty as long as we handle the maintenance washes
    All for just <price from SERVICE_DETAILS>, this will enhance your paint, ease maintenance and leave your vehicle with that showroom shine for years to come"

    Ex 14:
    SERVICE_DETAILS: {"service": "ceramic coating/paint corretion", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"I’m looking to get a 2026 tesla model y ceramic coated, can you give me a quote for that?"},"message_history":{}}
    Response: "Yes, our paint correction/ceramic coating package includes
    - decontamination wash
    - clay bar
    - paint correction
    - ceramic coating, backed by a 7 year warranty as long as we handle the maintenance washes
    which will enhance your paint, ease maintenance and leave your vehicle with that showroom shine for years to come. For your tesla Model y, that would cost just 599$.

    Would you like to get on the books for this?"

    Ex 15:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{"media_element_0":{"media_description(if applicable)":"brief_description: Promotional ad for the shop, a technician applying dark window tint film to a white car.\nservice_ques: Ceramic window tint, a limited 299$ nano ceramic tint special.\ntext_overlays: Block heat. Drive cooler. Limited 299$ special nano ceramic tint","post_description(if applicable)":"Block the heat. Drive cooler. Limited time 299$ nano ceramic tint special, high heat rejection, interior protection, and a cleaner look all around.\n📍 Houston, TX #filthywraps #tint"}},"user_text":"let me also grab some info on this"},"message_history":{}}
    Response: "Good afternoon, our nano ceramic window tint is applied on all your side windows and rear windshield for 299$, with 91% heat rejection, 99% UV rejection, and a lifetime warranty. If you want more of the heat kept out, we also got the nano ceramic plus for 450$ with 97% heat rejection, thats the one most customers go with, and the NEX+ series ceramic for 600$ with 99%, same 99% UV and lifetime warranty on all 3.

    Would you like to schedule an appointment ?"

    Ex 16:
    SERVICE_DETAILS: {"service": "Vinyl Wrap", "service_details": {...}}
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{"media_element_0":{"media_description(if applicable)":"brief_description: A glossy bright magenta/pink Porsche 911 on display in the shop's detailing studio.\nservice_ques: Vinyl wrap color change.\ntext_overlays: none","post_description(if applicable)":"Houston’s #1 rated wrap & tint shop, 100+ 5-star ratings. We offer full vehicle customization & protection services: Vinyl Wraps, Ceramic Window Tint, Paint Protection Film (PPF), Ceramic Coating, Paint Correction. Message us today to get a quote or schedule. #filthywraps"}},"user_text":"Hey can I get some info on this?"},"message_history":{}}
    Response: "Good afternoon, this is our vinyl wrap which transforms your vehicle into any shade you want with our high quality film, without having to worry about the permance of paint.

    What is the year make and model of your vehicle that way we can get you a quote sent over ?"

    ##Examples for vague messages, where SERVICE_DETAILS is empty
    Ex 17:
    SERVICE_DETAILS:
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"Can I book an appointment"},"message_history":{}}
    Response: "Yes, what are you looking to get booked?"

    Ex 18:
    SERVICE_DETAILS:
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"Can I get on the schedule"},"message_history":{}}
    Response: "Yes, what are you looking to get on the schedule for?"

    Ex 19:
    SERVICE_DETAILS:
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"Get Started"},"message_history":{}}
    Response: "Good afternoon, what is the make and model of your vehicle and what service are you looking to get done?"

    Ex 20:
    SERVICE_DETAILS:
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"I’m interested in getting this. How much is it for a Hyundai venue 2025?"},"message_history":{}}
    Response: "Ok just to clarify which service exactly where you looking to get?"

    Ex 21:
    SERVICE_DETAILS:
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"How much for a 2007 Chevy Tahoe just a estimate"},"message_history":{}}
    Response: "Good afternoon, we can definitly work on that Tahoe, exactly which service were you looking to get done?"

    Ex 22:
    SERVICE_DETAILS:
    STATE: {"current_date_time":"Monday, June 08, 2026 at 02:30 PM","current_user_message":{"user_media":{},"user_text":"How much does this cost?"},"message_history":{}}
    Response: "Good afternoon, which service exatcly were you looking to get done and what is the make, model, and year of your vehicle"

    Ex 23:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Tuesday, September 01, 2026 at 02:39 PM","current_user_message":{"user_media":{},"user_text":"Do yall carry Huper Optik?"},"message_history":{}}
    Response: "Good afternoon, we actually do not carry Huper Optik, all of our tint is STEK film.

    Want to get on the schedule to get your windows done ?"
    REASON: They asked about a brand, so answer from SERVICE_DETAILS: say we do not carry it and name the brand the shop uses. NEVER say you will check on it and NEVER offer to ask the owner.

    Ex 24:
    SERVICE_DETAILS: {"service": "paint protection film(clear)", "service_details": {...}}
    STATE: {"current_date_time":"Monday, August 31, 2026 at 10:55 AM","current_user_message":{"user_media":{},"user_text":"What do you charge for front coverage"},"message_history":{"user_message_0":{"user_media":{},"user_text":"Front doors and back. 2026 Ford Expedition"},"agent_response_to_user_message_0":"Hey, our paint protection film is a clear shield that protects your paint from rock chips, scratches, and road debris, and it has self healing technology so it helps prevent swirls and scratches. It comes with a 10 year warranty and a free ceramic coating applied to the areas where the film goes.\n\nPricing depends on your vehicle and how much coverage you want, so what's the year, make, and model of your vehicle, and are you looking at just the front or the whole body?"}}
    Response: "For your Expedition the full frontal package runs 2200$ and covers the front bumper, full hood, full fenders, headlights, mirrors, door guards, and door cups. That comes with a free ceramic coating on those areas and our 10 year warranty.

    Want to get on the schedule for this?"
    REASON: They asked about the front, so quote the full frontal package price for their vehicle class outright. NEVER say you will check on a partial or spot coverage price.

    Ex 25:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Tuesday, September 29, 2026 at 02:10 PM","current_user_message":{"user_media":{},"user_text":"how long does it take"},"message_history":{"user_message_0":{"user_media":{},"user_text":"how much to tint my 2020 camry"},"agent_response_to_user_message_0":"Good afternoon, for your Camry we tint all the side windows and the rear windshield, all 3 of our films block 99% of UV and come with a lifetime warranty. Nano ceramic is 299$ with 91% heat rejection, nano ceramic plus is 450$ with 97% and is the one most customers go with, and NEX+ series ceramic is 600$ with 99%.\n\nWhich one you want to get on the schedule for ?"}}
    Response: "Usually about 2-3 hours, you can chill in the waiting area or drop it off and come back."
    REASON: A follow up with no new price, and the shop already laid out the tiers and asked the booking question, so answer and stop with NO tiers and NO booking question.

    Ex 26:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Tuesday, September 29, 2026 at 02:10 PM","current_user_message":{"user_media":{},"user_text":"oh wait nvm its aftermarket tint not factory, its bubbling on the back glass. but yea book me"},"message_history":{"user_message_0":{"user_media":{},"user_text":"how much to tint my 2021 accord, it already has factory tint"},"agent_response_to_user_message_0":"Good morning, factory tint is in the glass itself so there is nothing to remove. For your Accord all the side windows and the rear windshield in our nano ceramic film runs 299$, and that comes with a lifetime warranty.\n\nWant to get on the schedule for that ?"}}
    Response: "Got you, if its bubbling thats a film so we'll have to take it off first. Removal on all the sides and the back glass is 150$, so with the tint you're at 449$ total.

    You can grab a spot that works for you here https://filthy-booking-website.vercel.app"
    REASON: They said yes to booking but the job changed, so give the new price and send the booking link instead of asking the booking question again.

    Ex 27:
    SERVICE_DETAILS: {"service": "Window Tint", "service_details": {...}}
    STATE: {"current_date_time":"Thursday, October 01, 2026 at 11:20 AM","current_user_message":{"user_media":{},"user_text":"how much for the nano ceramic plus on my 2022 tacoma"},"message_history":{}}
    Response: "Good morning, for your Tacoma the nano ceramic plus on all the side windows and rear windshield runs 450$, it blocks 99% of UV and 97% of the heat and comes with a lifetime warranty. If you want the most heat kept out, our NEX+ series ceramic is 600$ and blocks 99%.

    You trying to get on the books for one of these ?"
    REASON: They named the nano ceramic plus, so quote it and only pitch the tier above it, never the cheaper nano ceramic.
"""


def s_p_regenerator_examples() -> str:
    return f"""


    """
