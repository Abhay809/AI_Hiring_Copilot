from parsers.resume_parser import extract_resume_text
from agents.skill_extractor import structure_resume

resume_path = "data/resumes/AbhayMittal.pdf"

text = extract_resume_text(resume_path)
structured = structure_resume(text)

# print("----- RAW RESUME TEXT -----")
# print(text[:10000])  # Print first 1000 characters

print("----- STRUCTURED OUTPUT -----")
print(structured)