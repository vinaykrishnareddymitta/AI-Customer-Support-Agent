from model import ask_ai



def answer_customer(
question,
company_data
):


    prompt=f"""

You are customer support AI.

Answer only using company data.


Company Knowledge:

{company_data}


Customer:

{question}


"""


    return ask_ai(prompt)