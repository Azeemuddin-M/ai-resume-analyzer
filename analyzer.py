import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

def analyze_resume(text):
    prompt = f"""
    You are a professional resume reviewer.

    Analyze the resume below and give structured output:

    Resume:
    {text}

    Format:
    Skills:
    - ...

    Strengths:
    - ...

    Weaknesses:
    - ...

    Suggestions:
    - ...

    Also give a Resume Score out of 10.
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content


def match_resume_job(resume, job_desc):
    prompt = f"""
    Compare the resume and job description below.

    Resume:
    {resume}

    Job Description:
    {job_desc}

    Give output:

    Match Score (out of 100):
    
    Matching Skills:
    - ...

    Missing Skills:
    - ...

    Suggestions:
    - ...
    """

    response = client.chat.completions.create(
        model="openai/gpt-oss-120b",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content