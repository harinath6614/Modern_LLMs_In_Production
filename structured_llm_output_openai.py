import os
from dotenv import load_dotenv
from openai import OpenAI
from pydantic import BaseModel

load_dotenv()


client = OpenAI(
    api_key=os.getenv(
        "OPENAI_API_KEY"
    )
)



class Person(BaseModel):
    name: str
    age: int
    job: str
    city: str
    email: str 


# --------------------------------------------------
# EXTRACT INFORMATION
# --------------------------------------------------

def extract_person(text):

    response = (
        client.responses.parse(

            model="gpt-5-mini",

            input=[
                {
                    "role": "system",
                    "content":
                        "Extract the person's "
                        "information."
                },

                {
                    "role": "user",
                    "content": text
                }
            ],

            text_format=Person
        )
    )

    return response.output_parsed




# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    text = """

    John is 28 years old.

    He works as an AI Engineer.

    He currently lives in Delhi.

    His email address is john.doe@example.com.

    He is passionate about developing innovative AI solutions and enjoys hiking in his free time.

    """

    person = extract_person(
        text
    )


    print(
        "\nSTRUCTURED RESULT\n"
    )

    print(
        person.model_dump_json(
            indent=2
        )
    )


    print(
        "\nName:",
        person.name
    )

    print(
        "Age:",
        person.age
    )

    print(
        "Job:",
        person.job
    )

    print(
        "City:",
        person.city
    )

    print(
        "Email:",
        person.email
    )


if __name__ == "__main__":

    main()