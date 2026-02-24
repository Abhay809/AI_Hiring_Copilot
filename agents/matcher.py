def match_candidate(candidate_json, jd_json):
    prompt = open("prompts/matching_prompt.txt").read()

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": prompt},
            {"role": "user", "content": f"""
Candidate: {candidate_json}
Job Description: {jd_json}
"""}
        ]
    )

    return response.choices[0].message.content
