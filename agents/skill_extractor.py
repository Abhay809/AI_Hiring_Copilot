import json
from openai import OpenAI

client = OpenAI()

def structure_resume(resume_text):
    prompt = open("prompts/resume_prompt.txt").read()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": resume_text}
        ],
        temperature=0  # important for consistency
    )

    content = response.choices[0].message.content

    try:
        structured_data = json.loads(content)
        return structured_data
    except json.JSONDecodeError:
        print("⚠️ LLM did not return valid JSON")
        print(content)
        return None