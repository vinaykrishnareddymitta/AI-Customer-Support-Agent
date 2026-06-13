def escalate(sentiment):


    if "Angry" in sentiment:

        return "Transfer to Human Agent"


    else:

        return "AI handled successfully"