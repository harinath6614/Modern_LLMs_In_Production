from custom_llm_gateway import LLMGateway
from dotenv import load_dotenv

load_dotenv()

llm_gateway = LLMGateway()


def main():

    print(
        "\nLLM GATEWAY"
    )

    provider = input(
        "\nProvider "
        "(openai/groq/gemini): "
    )

    prompt = input(
        "\nEnter prompt: "
    )

    try:

        answer = llm_gateway.generate(
            provider,
            prompt
        )

        print(
            "\nAI RESPONSE\n"
        )

        print(answer)

    except Exception as error:

        print(
            "\nError:",
            error
        )


if __name__ == "__main__":

    main()