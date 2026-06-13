from fastapi import FastAPI,UploadFile,File


from pdf_reader import read_pdf

from agents.support_agent import answer_customer

from agents.sentiment_agent import sentiment

from agents.ticket_agent import create_ticket

from agents.escalation_agent import escalate



app=FastAPI()


knowledge=""



@app.post("/upload-doc")


async def upload(
file:UploadFile=File(...)
):


    global knowledge


    path="documents/"+file.filename


    with open(path,"wb") as f:


        f.write(
        await file.read()
        )


    knowledge=read_pdf(path)


    return {

    "message":"Knowledge uploaded"

    }




@app.post("/chat")


def chat(

name:str,

question:str

):


    reply=answer_customer(
    question,
    knowledge
    )


    mood=sentiment(
    question
    )



    if "Angry" in mood:


        create_ticket(
        name,
        question,
        mood
        )


    return {


    "AI Reply":reply,


    "Sentiment":mood,


    "Escalation":

    escalate(mood)


    }