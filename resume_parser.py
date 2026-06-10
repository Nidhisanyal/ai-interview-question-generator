import os
import re

def parse_resume(resume_path):
    """Parse a plain‑text resume and extract basic sections.

    Returns a dict with keys: 'skills', 'experience', 'education', 'projects'.
    Each value is a list of strings (keywords or short phrases).
    """
    if not os.path.isfile(resume_path):
        raise FileNotFoundError(f"Resume file not found: {resume_path}")

    with open(resume_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # Simple heuristics – look for headings followed by bullet lines
    sections = {
        'skills': [],
        'experience': [],
        'education': [],
        'projects': []
    }

    # Normalise line endings
    lines = [ln.strip() for ln in content.splitlines()]
    current_section = None
    heading_patterns = {
        'skills': re.compile(r'(?i)^(skills|technical skills)[:]?$', re.IGNORECASE),
        'experience': re.compile(r'(?i)^(experience|work experience|employment history)[:]?$', re.IGNORECASE),
        'education': re.compile(r'(?i)^(education|academic background)[:]?$', re.IGNORECASE),
        'projects': re.compile(r'(?i)^(projects|personal projects)[:]?$', re.IGNORECASE),
    }

    bullet_regex = re.compile(r'^[\-\*\+]\s+(.*)')
    for line in lines:
        if not line:
            continue
        # Detect section headings
        matched = False
        for sec, pat in heading_patterns.items():
            if pat.match(line):
                current_section = sec
                matched = True
                break
        if matched:
            continue
        # If inside a known section, collect bullet items
        if current_section and bullet_regex.match(line):
            item = bullet_regex.match(line).group(1).strip()
            sections[current_section].append(item)
        # Fallback: gather skill‑like comma‑separated line under Skills heading
        elif current_section == 'skills' and ',' in line:
            parts = [p.strip() for p in line.split(',') if p.strip()]
            sections['skills'].extend(parts)
    return sections
