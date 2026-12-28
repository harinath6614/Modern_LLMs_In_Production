import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(
    api_key = os.getenv("GROQ_API_KEY")
)

#----------------------------------------
# CHOOSE REASONING LEVEL
#----------------------------------------

def choose_reasoning_effort(
        task_type
):
    if task_type == "simple":

        return "low"

    elif task_type == "normla":

        return "medium"

    elif task_type == "complex":

        return "high"

    return "medium"



def ask_model(prompt, task_type):

    effort = choose_reasoning_effort(task_type)

    print(f"\nReasoning Effort: {effort}")

    response = client.chat.completions.create(

        model="openai/gpt-oss-20b",

        reasoning_effort=effort,

        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return response.choices[0].message.content



# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    print(
        "\nREASONING MODEL DEMO"
    )

    print(
        "\nTask types:"
    )

    print("simple")
    print("normal")
    print("complex")

    task_type = input(
        "\nChoose task type: "
    ).lower()

    prompt = input(
        "\nEnter your question: "
    )

    try:

        result = ask_model(
            prompt,
            task_type
        )

        print(
            "\nAI RESPONSE\n"
        )

        print(result)

    except Exception as error:

        print(
            "\nError:",
            error
        )


if __name__ == "__main__":

    main()