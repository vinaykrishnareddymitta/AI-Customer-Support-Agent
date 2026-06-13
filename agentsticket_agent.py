from database import conn,cursor



def create_ticket(
name,
issue,
sentiment
):


    cursor.execute(

    """

    INSERT INTO tickets

    (customer_name,issue,sentiment,status)

    VALUES(%s,%s,%s,'OPEN')

    """,

    (
    name,
    issue,
    sentiment
    )

    )


    conn.commit()


    return "Ticket Created"