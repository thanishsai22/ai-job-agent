import requests
import pandas as pd
from bs4 import BeautifulSoup

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

priority_skills = [
"python",
"sql",
"machine learning",
"data engineer",
"data scientist",
"etl",
"power bi",
"deep learning",
"ai",
"nlp",
"pandas",
"cloud",
"aws",
"azure"
]
############################
# LOAD RESUME
############################

with open("data/resume.txt","r") as f:
    resume_text = f.read()


############################
# LOAD COMPANIES
############################

with open("data/greenhouse_companies.txt") as f:
    companies = [line.strip() for line in f.readlines()]


############################
# COLLECT JOBS
############################

jobs = []

for company in companies:

    url = f"https://boards-api.greenhouse.io/v1/boards/{company}/jobs"

    try:
        r = requests.get(url)

        if r.status_code == 200:

            data = r.json()["jobs"]

            for job in data:

                jobs.append({
                    "company": company,
                    "title": job["title"],
                    "location": job["location"]["name"],
                    "description": job["title"] + " " + company,
                    "url": job["absolute_url"]
                })

    except:
        pass
############################
# CREATE DATAFRAME
############################

df = pd.DataFrame(jobs)


############################
# FILTER RELEVANT JOBS
############################

keywords = [

"data",
"machine learning",
"ai",
"analytics",
"python",
"engineer",
"scientist"

]

df = df[df["title"].str.lower().str.contains("|".join(keywords))]


############################
# NLP MATCHING
############################

texts = df["description"].tolist()

vectorizer = TfidfVectorizer()

vectors = vectorizer.fit_transform([resume_text] + texts)

similarities = cosine_similarity(vectors[0:1], vectors[1:]).flatten()

scores = []

for i, text in enumerate(texts):

    score = similarities[i]

    text_lower = text.lower()

    for skill in priority_skills:
        if skill in text_lower:
            score += 0.05

    scores.append(score)

df["match_score"] = scores

df = df.sort_values("match_score", ascending=False)

df = df.head(50)

df.to_excel("outputs/ranked_jobs.xlsx", index=False)

print("Top 50 ranked jobs saved.")