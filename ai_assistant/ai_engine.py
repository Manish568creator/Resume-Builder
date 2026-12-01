import os
import json
import random
import re
import urllib.request
import urllib.error

ROLE_SKILL_MAP = {
    'python': ['Python', 'Django', 'FastAPI', 'PostgreSQL', 'Docker', 'Redis', 'Celery', 'REST APIs', 'Git', 'Pytest'],
    'full stack': ['JavaScript', 'TypeScript', 'React', 'Python', 'Django', 'Node.js', 'SQL', 'HTML5/CSS3', 'Tailwind', 'Git', 'Docker'],
    'frontend': ['React', 'TypeScript', 'Next.js', 'JavaScript (ES6+)', 'Tailwind CSS', 'Redux / Zustand', 'HTML5 & CSS3', 'REST APIs', 'Figma', 'Jest'],
    'backend': ['Python', 'Django', 'FastAPI', 'PostgreSQL', 'Microservices', 'Redis', 'Docker', 'AWS', 'CI/CD', 'Unit Testing'],
    'data': ['Python', 'SQL', 'Pandas', 'NumPy', 'Scikit-Learn', 'Power BI / Tableau', 'Machine Learning', 'Data Visualization', 'Git'],
    'devops': ['Docker', 'Kubernetes', 'AWS / GCP', 'CI/CD Pipelines', 'Linux', 'Terraform', 'Bash Scripting', 'Monitoring (Prometheus/Grafana)'],
    'software': ['Data Structures & Algorithms', 'Python', 'Java/C++', 'SQL', 'Git', 'System Design', 'Agile/Scrum', 'Problem Solving'],
}

STAR_VERBS = [
    'Spearheaded', 'Architected', 'Engineered', 'Orchestrated', 'Accelerated',
    'Optimized', 'Revamped', 'Automated', 'Scaled', 'Pioneered'
]

STAR_METRICS = [
    'boosting system throughput by 38%',
    'cutting page load latency by 45%',
    'reducing cloud infrastructure costs by 22%',
    'improving team code delivery velocity by 30%',
    'serving over 50,000+ daily active users with 99.9% uptime',
    'decreasing critical bug incidence by 40% through automated unit testing'
]


def call_gemini_api(prompt, api_key=None):
    key = api_key or os.getenv('GEMINI_API_KEY')
    if not key:
        return None

    # Using Gemini 1.5 Flash REST endpoint
    url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-1.5-flash:generateContent?key={key}"
    payload = {
        "contents": [{"parts": [{"text": prompt}]}],
        "generationConfig": {"temperature": 0.7, "maxOutputTokens": 800}
    }
    data = json.dumps(payload).encode('utf-8')
    req = urllib.request.Request(url, data=data, headers={'Content-Type': 'application/json'}, method='POST')
    try:
        with urllib.request.urlopen(req, timeout=12) as response:
            result = json.loads(response.read().decode('utf-8'))
            candidates = result.get('candidates', [])
            if candidates:
                content = candidates[0].get('content', {})
                parts = content.get('parts', [])
                if parts:
                    return parts[0].get('text', '').strip()
    except Exception as e:
        print(f"Gemini API request failed: {e}")
        return None
    return None


def generate_summary(role, experience_years=None, skills=None, api_key=None):
    role_name = role or 'Software Engineer'
    skills_text = skills or 'Python, Django, React, SQL'

    if api_key or os.getenv('GEMINI_API_KEY'):
        prompt = (
            f"Write a compelling 3-4 sentence professional resume summary for a {role_name} "
            f"with expertise in {skills_text}. Emphasize key strengths, problem-solving, and quantifiable business value. "
            f"Return only the summary text without markdown headings or quotes."
        )
        ai_res = call_gemini_api(prompt, api_key)
        if ai_res:
            return ai_res

    # Intelligent Fallback
    summaries = [
        f"Results-driven and innovative {role_name} with strong expertise in {skills_text}. Proven track record of architecting high-performance applications, streamlining workflows, and delivering scalable software solutions in agile cross-functional environments. Passionate about leveraging cutting-edge technologies to solve complex business problems and enhance user experiences.",
        f"Dynamic and detail-oriented {role_name} skilled in {skills_text}. Experienced in developing resilient, maintainable software architectures and optimizing production performance. Adept at rapid problem-solving, code quality advocacy, and collaborating with cross-functional teams to deliver impactful digital products on schedule.",
        f"Passionate {role_name} with hands-on proficiency across {skills_text}. Dedicated to building robust software systems, writing clean maintainable code, and driving measurable engineering impact. Committed to continuous learning, engineering excellence, and elevating team velocity."
    ]
    return random.choice(summaries)


def enhance_bullet_point(bullet_text, role=None, api_key=None):
    if not bullet_text or not bullet_text.strip():
        return "Spearheaded end-to-end feature development, boosting performance by 35% and improving user engagement."

    clean_text = bullet_text.strip().lstrip('•-* ').strip()

    if api_key or os.getenv('GEMINI_API_KEY'):
        prompt = (
            f"Transform this resume bullet point into a high-impact STAR method achievement bullet point "
            f"starting with a strong action verb and including a realistic measurable metric: '{clean_text}'. "
            f"Return ONLY the enhanced bullet point line, no preamble."
        )
        ai_res = call_gemini_api(prompt, api_key)
        if ai_res:
            return ai_res.lstrip('•-* ').strip('\"\'')

    # Heuristic Fallback
    verb = random.choice(STAR_VERBS)
    metric = random.choice(STAR_METRICS)

    # Clean leading weak words
    weak_prefixes = ['worked on', 'responsible for', 'helped with', 'did', 'made', 'created', 'built', 'developed']
    processed = clean_text
    for p in weak_prefixes:
        if processed.lower().startswith(p):
            processed = processed[len(p):].strip()
            break

    return f"{verb} {processed}, {metric}."


def suggest_skills_for_role(role, api_key=None):
    if not role:
        role = 'Full Stack Developer'

    if api_key or os.getenv('GEMINI_API_KEY'):
        prompt = (
            f"Return a comma-separated list of the top 12 industry-standard technical skills, tools, and libraries "
            f"for a '{role}' in modern job markets. Output only the comma-separated skill names."
        )
        ai_res = call_gemini_api(prompt, api_key)
        if ai_res:
            skills = [s.strip() for s in ai_res.split(',') if s.strip()]
            if skills:
                return skills

    # Heuristic Lookup
    r_lower = role.lower()
    for key, skills in ROLE_SKILL_MAP.items():
        if key in r_lower:
            return skills

    return ROLE_SKILL_MAP['full stack']
