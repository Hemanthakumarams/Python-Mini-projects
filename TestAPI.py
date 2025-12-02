from openai import OpenAI
client = OpenAI(
    api_key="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"
    )

response = client.responses.create(
    model="gpt-5",
    input="Write a short bedtime story about a unicorn."
)

print(response.output_text)
