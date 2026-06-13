import fitz



def read_pdf(path):


    pdf=fitz.open(path)

    text=""


    for page in pdf:

        text+=page.get_text()


    return text