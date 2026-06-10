# AI-Based Interview Question Generator

## Overview

This project automatically generates interview questions tailored to a candidate’s resume and a target job role. It extracts key information from resumes using NLP, categorizes skills, and creates technical, behavioral, and situational questions. Optionally, difficulty levels and hints are provided.

## Structure

- `generate_questions.py` – Main script that loads a resume, processes it, and generates questions.
- `requirements.txt` – Python dependencies.
- `sample_resumes/` – Example resume files.

## Usage

```bash
python generate_questions.py --resume sample_resumes/sample_software_eng.txt --role "Data Scientist"
```

The script will output generated questions to the console or a JSON file.
