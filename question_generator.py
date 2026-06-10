import json
import os
import random


def _load_template(role: str) -> dict:
    """Load a JSON template for the given role.

    The function looks for a file named ``<role>.json`` (lower‑cased, spaces
    replaced with underscores) inside the ``templates`` directory. If the
    specific file does not exist, it falls back to ``generic.json``.
    """
    base_dir = os.path.join(os.path.dirname(__file__), "templates")
    role_file = os.path.join(base_dir, f"{role.lower().replace(' ', '_')}.json")
    generic_file = os.path.join(base_dir, "generic.json")
    template_path = role_file if os.path.isfile(role_file) else generic_file
    with open(template_path, "r", encoding="utf-8") as f:
        return json.load(f)


def _substitute(question: str, skill: str) -> str:
    """Replace the ``{{skill}}`` placeholder with the actual skill name."""
    return question.replace("{{skill}}", skill)


def generate_questions(resume_data: dict, role: str, difficulty: str = "medium") -> list:
    """Generate a list of interview questions for *role*.

    Parameters
    ----------
    resume_data: dict
        Parsed resume information – must contain a ``skills`` list.
    role: str
        Target job role (e.g., "Software Engineer").
    difficulty: str, optional
        One of ``easy``, ``medium`` or ``hard``. Determines how many
        questions are drawn from each category.
    """
    template = _load_template(role)
    questions = []
    # ---- Technical questions (one per skill) ----
    skill_list = resume_data.get("skills", [])
    max_tech = {"easy": 3, "medium": 5, "hard": 7}.get(difficulty, 5)
    for skill in skill_list[:max_tech]:
        if "technical" in template:
            q_template = random.choice(template["technical"])
            questions.append(_substitute(q_template, skill))
    # ---- Behavioral questions ----
    behav_count = {"easy": 2, "medium": 3, "hard": 4}.get(difficulty, 3)
    behavioral_pool = template.get("behavioral", [])
    for _ in range(min(behav_count, len(behavioral_pool))):
        questions.append(random.choice(behavioral_pool))
    # ---- Situational questions ----
    situ_count = {"easy": 1, "medium": 2, "hard": 3}.get(difficulty, 2)
    situ_pool = template.get("situational", [])
    for _ in range(min(situ_count, len(situ_pool))):
        questions.append(random.choice(situ_pool))
    return questions
