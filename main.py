from groq import Groq
from dotenv import load_dotenv
import os

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

while True:
    prompt = input("Enter your prompt: ")
    history =[
        {
            "role": "user",
            "content": prompt
        },
    ]
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=history,
        temperature=1,
        max_completion_tokens=1024,
        top_p=1,
        stream=True,
        stop=None
    )

    ai_result = "".join(res.choices[0].delta.content or "" for res in response)
    print("\nAI:", ai_result)
    history.append({
        "role":"user",
        "content":prompt
    })
    history.append({
        "role":"assistant",
        "content":ai_result
    })