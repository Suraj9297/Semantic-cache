from openai import OpenAI
from app.core.config import OPENAI_API_KEY

client = OpenAI(api_key=OPENAI_API_KEY)


def generate_response(query: str):
    response = client.responses.create(
        model="gpt-4.1-mini",
        input=query
    )

    return response.output_text