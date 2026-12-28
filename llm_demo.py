import os
from dotenv import load_dotenv
from openai import OpenAI
from anthropic import Anthropic
from groq import Groq
from google import genai

#----------------------------------------------
# LOAD ENVIRONMMENTAL VARIABLES
#----------------------------------------------

load_dotenv()

#--------------------------
# CREATE CLIENTS
#--------------------------

openai_client = OpenAI(
    api_key = os.getenv("OPENAI_API_KEY")
)

anthropic_client = Anthropic(
    api_key = os.getenv("ANTHROPIC_API_KEY")
)

gemini_client = genai.Client(
    api_key = os.getenv("GEMINI_API_KEY")
)

groq_client = Groq(
    api_key = os.getenv("GROQ_API_KEY")
)




#----------------------------------------------
# OPENAI
#----------------------------------------------

def ask_openai(prompt):
    response = openai_client.responses.create(
        model = "gpt-5-mini",

        input = prompt
    )
    return response.output_text



#----------------------------------------------
# ANTHROPIC 
#----------------------------------------------

def ask_anthropic(prompt):
    response = anthropic_client.messages.create(

        model = "claude-sonnet-4-6",

        max_token = 500,

        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

    return response.content[0].text



#----------------------------------------------
# GEMINI
#----------------------------------------------

def ask_gemini(prompt):

    response =  gemini_client.models.generate_content(
        model = "gemini-4-carbon",

        contents=prompt
    )

    return response.text


#-------------------------------------------------------
#GROQ
#-------------------------------------------------------

def ask_groq(prompt):
    response = groq_client.chat.completions.create(
        model = "openai/gpt-oss-20b",


        messages=[
            {
                "role" : "user",
                "content" : prompt
            }
        ]
    )

    return response.choices[0].message.content









# --------------------------------------------------
# MAIN PROGRAM
# --------------------------------------------------

def main():

    print("\n==============================")
    print("MULTI LLM DEMO")
    print("==============================")

    print("\nChoose Provider")

    print("1. OpenAI")
    print("2. Anthropic")
    print("3. Gemini")
    print("4. Groq")

    choice = input(
        "\nEnter choice: "
    )

    prompt = input(
        "\nAsk something: "
    )

    try:

        if choice == "1":

            answer = ask_openai(
                prompt
            )

        elif choice == "2":

            answer = ask_anthropic(
                prompt
            )

        elif choice == "3":

            answer = ask_gemini(
                prompt
            )

        elif choice == "4":

            answer = ask_groq(
                prompt
            )

        else:

            print(
                "Invalid provider."
            )

            return

        print("\n==============================")
        print("AI RESPONSE")
        print("==============================")

        print(answer)

    except Exception as error:

        print(
            "\nSomething went wrong:"
        )

        print(error)


if __name__ == "__main__":

    main()