import json

def load_jobs():
    with open('data/jobs.json') as f:
        return json.load(f)
