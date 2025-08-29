from openai import OpenAI

client = OpenAI(
  api_key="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"
)

response = client.responses.create(
  model="gpt-4o-mini",
  input="Men api kalitni oldim lekin model='gpt-4o-mini', turibdi shuni gpt-4o o'zgatirmoqchiman buni qanday qilsam bo'ladi menga buni python misolida tushuntir",
  store=True,
)

print(response.output_text)
