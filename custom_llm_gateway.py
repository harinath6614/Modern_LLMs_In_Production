import os 
from openai import OpenAI
from groq import Groq 
from google import genai
from dotenv import load_dotenv

load_dotenv()

class LLMGateway:
    def __init__(self):

        self.openai = OpenAI(
            api_key=os.getenv(
                "OPENAI_API_KEY"
            )
        )

        self.groq = Groq(
            api_key=os.getenv(
                "GROQ_API_KEY"
            )
        )

        self.gemini = genai.Client(
            api_key=os.getenv(
                "GEMINI_API_KEY"
            )
        )


    # ---------------------------------------------
    # OPENAI
    # ---------------------------------------------

    def _openai(
        self,
        prompt
    ):

        response = (
            self.openai.responses.create(

                model="gpt-5-mini",

                input=prompt
            )
        )

        return response.output_text




    # ---------------------------------------------
    # GROQ
    # ---------------------------------------------

    def _groq(
        self,
        prompt
    ):

        response = (
            self.groq.chat.completions.create(

                model=
                    "openai/gpt-oss-20b",

                messages=[
                    {
                        "role": "user",
                        "content": prompt
                    }
                ]
            )
        )

        return (
            response.choices[0].message.content
        )




    # ---------------------------------------------
    # GEMINI
    # ---------------------------------------------

    def _gemini(
        self,
        prompt
    ):

        response = (
            self.gemini.models.generate_content(

                model=
                    "gemini-helium",

                contents=prompt
            )
        )

        return response.text





    # ---------------------------------------------
    # COMMON INTERFACE
    # ---------------------------------------------

    def generate(
        self,
        provider,
        prompt
    ):

        provider = provider.lower()


        if provider == "openai":

            return self._openai(
                prompt
            )


        if provider == "groq":

            return self._groq(
                prompt
            )


        if provider == "gemini":

            return self._gemini(
                prompt
            )


        raise ValueError(
            f"Unsupported provider: "
            f"{provider}"
        )