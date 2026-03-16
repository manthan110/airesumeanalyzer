import json

def extract_skills(tokens):
    with open('data/skills.json') as f:
        skills = json.load(f)

    return list(set(token for token in tokens if token in skills))
