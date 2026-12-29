
import os
from dotenv import load_dotenv
from groq import Groq
from pydantic import BaseModel, ConfigDict

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


# --------------------------------------------------
# PYDANTIC MODEL
# --------------------------------------------------

class Person(BaseModel):

    model_config = ConfigDict(
        extra="forbid"
    )


    name: str
    age: int
    job: str
    city: str
    email: str


# --------------------------------------------------
# EXTRACT INFORMATION
# --------------------------------------------------

def extract_person(text):

    response = client.chat.completions.create(

        model="openai/gpt-oss-20b",

        messages=[
            {
                "role": "system",
                "content": (
                    "Extract the person's information. "
                    "Return the information as JSON "
                    "following the provided schema."
                )
            },
            {
                "role": "user",
                "content": text
            }
        ],

        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "person",
                "strict": True,
                "schema": Person.model_json_schema()
            }
        }
    )

    result = response.choices[0].message.content

    return Person.model_validate_json(result)


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    text = """
    John is 28 years old.

    He works as an AI Engineer.

    He currently lives in Delhi.

    His email address is john.doe@example.com.

    He is passionate about developing innovative AI
    solutions and enjoys hiking in his free time.
    """

    person = extract_person(text)

    print("\nSTRUCTURED RESULT\n")

    print(person.model_dump_json(indent=2))

    print("\nIndividual Fields\n")

    print("Name:", person.name)
    print("Age:", person.age)
    print("Job:", person.job)
    print("City:", person.city)
    print("Email:", person.email)


if __name__ == "__main__":
    main()
