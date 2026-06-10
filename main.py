import argparse
import json
import os
from resume_parser import parse_resume
from question_generator import generate_questions

def main():
    """Entry point for the Interview Question Generator.

    Handles missing arguments gracefully by falling back to sample data.
    """
    parser = argparse.ArgumentParser(description='AI Interview Question Generator')
    parser.add_argument('--resume', help='Path to resume text file')
    parser.add_argument('--role', help='Target job role')
    parser.add_argument('--output', default='stdout', help='Output destination: stdout or file path')
    parser.add_argument('--difficulty', choices=['easy','medium','hard'], default='medium', help='Question difficulty level')
    args = parser.parse_args()

    # Provide defaults if arguments missing
    if not args.resume:
        args.resume = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'apps', 'sample_resumes', 'sample_software_eng.txt'))
    if not args.role:
        args.role = 'Software Engineer'

    # Parse the resume
    try:
        resume_data = parse_resume(args.resume)
    except FileNotFoundError as e:
        print(f"Error: Resume file not found – {e}")
        return
    except Exception as e:
        print(f"Error while parsing resume: {e}")
        return

    # Generate questions
    questions = generate_questions(resume_data, args.role, args.difficulty)

    # Prepare output JSON
    output_data = json.dumps({"role": args.role, "questions": questions}, indent=2)
    if args.output == 'stdout':
        print(output_data)
    else:
        try:
            with open(args.output, 'w', encoding='utf-8') as f:
                f.write(output_data)
        except OSError as e:
            print(f"Error writing output file: {e}")
            return

if __name__ == '__main__':
    main()
