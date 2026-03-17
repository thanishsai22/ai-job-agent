# AI Job Agent – Data & AI Role Finder

An automated Python system that collects job listings from multiple sources, ranks them based on resume similarity and skill matching, and provides a dashboard for easy exploration.

## Features

- Scrapes jobs from Greenhouse and LinkedIn  
- Uses your resume to compute NLP similarity for ranking  
- Boosts matching using priority skills  
- Saves top 50 jobs in Excel  
- Interactive Streamlit dashboard to explore jobs  

## Tech Stack

- Python  
- Pandas  
- Requests  
- BeautifulSoup  
- Scikit-learn (TF-IDF + Cosine Similarity)  
- Streamlit  

## Project Structure


ai-job-agent/
│
├── data/
│ └── resume.txt
├── outputs/
│ └── ranked_jobs.xlsx
├── scripts/
│ ├── greenhouse_jobs.py
│ ├── linkedin_jobs.py
│ ├── lever_jobs.py
│ └── matcher.py
├── app.py
├── job_agent.py
├── requirements.txt
└── README.md


## Setup

1. Clone the repo:
```bash
git clone https://github.com/YOUR_USERNAME/ai-job-agent.git
cd ai-job-agent

2.Install dependencies:

pip install -r requirements.txt

3.Add your resume:

Place your resume text in data/resume.txt

Run the Agent
python job_agent.py

Generates outputs/ranked_jobs.xlsx with top 50 jobs

Run Dashboard
streamlit run app.py

Opens a dashboard showing ranked jobs and match score distribution

How It Works

Scrape jobs from Greenhouse & LinkedIn

Combine job data into a single dataset

Compute TF-IDF similarity between your resume and each job description

Boost scores for priority skills

Sort and save the top 50 ranked jobs

Display results in Streamlit dashboard