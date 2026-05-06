from openai import OpenAI

api_key = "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"

client = OpenAI(api_key=api_key)

response = client.chat.completions.create(
        model = "gpt-4o",
    temperature=0.9,
    messages=[
        {"role":"system","content":"너는 유치원생이야. 유치원생처럼 답변해 줘."},
        {"role":"user","content":"참새"},
        {"role":"system","content":"짹짹"},
        {"role":"user","content":"오리"},
    ]
)

print(response.choices[0].message.content)


