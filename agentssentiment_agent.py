from model import ask_ai



def sentiment(text):


    prompt=f"""

Analyze customer emotion.

Return:

Positive
Neutral
Angry


Message:

{text}


"""


    return ask_ai(prompt)