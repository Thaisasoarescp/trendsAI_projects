import os
import openai

client = openai.OpenAI(
    base_url=os.getenv("LINK"),
    api_key="anything",
    http_client=openai.DefaultHttpxClient(verify=False),
    timeout=300,
)

MODEL = os.getenv("MODELO")
system = os.getenv("SYSTEM_PROMPT")

def answer(question, history):

    response = client.chat.completions.create(
        model=MODEL,
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": question}],
    )

    return response.choices[0].message.content

