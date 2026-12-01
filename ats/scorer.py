import re
from collections import Counter

STRONG_ACTION_VERBS = {
    'spearheaded', 'orchestrated', 'architected', 'engineered', 'developed', 'designed',
    'implemented', 'accelerated', 'optimized', 'scaled', 'streamlined', 'automated',
    'revamped', 'deployed', 'championed', 'transformed', 'negotiated', 'maximized',
    'reduced', 'boosted', 'curated', 'integrated', 'formulated', 'executed',
    'delivered', 'consolidated', 'modernized', 'pioneered', 'supervised', 'directed',
    'collaborated', 'authored', 'established', 'initiated', 'generated', 'produced',
    'solved', 'debugged', 'refactored', 'mentored', 'trained', 'led', 'managed'
}

COMMON_TECH_SKILLS = {
    'python', 'django', 'fastapi', 'flask', 'javascript', 'typescript', 'react', 'vue',
    'angular', 'next.js', 'node.js', 'express', 'sql', 'postgresql', 'mysql', 'sqlite',
    'mongodb', 'redis', 'aws', 'azure', 'gcp', 'docker', 'kubernetes', 'ci/cd', 'git',
    'github', 'gitlab', 'linux', 'rest api', 'graphql', 'html', 'css', 'tailwind',
    'bootstrap', 'microservices', 'celery', 'machine learning', 'deep learning', 'pandas',
    'numpy', 'scikit-learn', 'tensorflow', 'pytorch', 'nlp', 'data analysis', 'power bi',
    'tableau', 'agile', 'scrum', 'jira', 'figma', 'unit testing', 'pytest', 'selenium',
    'c++', 'java', 'c#', '.net', 'spring boot', 'kafka', 'elasticsearch'
}

STOPWORDS = {
    'the', 'and', 'for', 'with', 'that', 'this', 'from', 'have', 'are', 'was', 'were',
    'will', 'your', 'about', 'our', 'their', 'which', 'been', 'would', 'could', 'should',
    'these', 'those', 'into', 'over', 'after', 'than', 'them', 'must', 'each', 'such',
    'more', 'most', 'other', 'some', 'what', 'when', 'where', 'who', 'why', 'how', 'all',
    'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor',
    'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 'can', 'just', 'now'
}


def extract_keywords_from_text(text):
    if not text:
        return []
    clean_text = text.lower()
    found = set()
    for s in COMMON_TECH_SKILLS:
        if re.search(r'\b' + re.escape(s) + r'\b', clean_text):
            found.add(s)
    tokens = re.findall(r'\b[a-zA-Z]{3,20}\b', clean_text)
    for t in tokens:
        if t not in STOPWORDS and len(t) > 3 and t in COMMON_TECH_SKILLS:
            found.add(t)
    return sorted(list(found))


def calculate_ats_score(resume, job_description=None):
    score = 0
    breakdown = {}
    recommendations = []

    # 1. Contact Info (Max 15)
    c_score = 0
    pi = getattr(resume, 'personal_info', None)
    if pi:
        if pi.full_name and len(pi.full_name.strip()) > 2:
            c_score += 4
        else:
            recommendations.append('Add your full name in personal info.')
        if pi.email and '@' in pi.email:
            c_score += 3
        else:
            recommendations.append('Provide a valid email address.')
        if pi.phone and len(pi.phone.strip()) >= 7:
            c_score += 3
        else:
            recommendations.append('Include a contact phone number.')
        if pi.location:
            c_score += 2
        if pi.linkedin or pi.github or pi.website:
            c_score += 3
        else:
            recommendations.append('Add your LinkedIn or GitHub profile link to boost recruiter trust.')
    else:
        recommendations.append('Complete your Personal Information section.')
    c_score = min(c_score, 15)
    breakdown['contact_info'] = {'score': c_score, 'max': 15, 'label': 'Contact Information'}
    score += c_score

    # 2. Professional Summary (Max 15)
    s_score = 0
    s_text = pi.summary.strip() if (pi and pi.summary) else ''
    words = len(s_text.split())
    if words >= 30:
        s_score = 15
    elif words >= 15:
        s_score = 10
        recommendations.append('Expand summary to 3-4 impactful sentences (40-60 words).')
    elif words > 0:
        s_score = 5
        recommendations.append('Your summary is brief. Use the AI Summary generator to enhance it.')
    else:
        recommendations.append('Add a compelling Professional Summary highlighting your experience and goals.')
    breakdown['summary'] = {'score': s_score, 'max': 15, 'label': 'Professional Summary'}
    score += s_score

    # 3. Work Experience & Impact (Max 25)
    e_score = 0
    exps = list(resume.experiences.all())
    if exps:
        e_score += 8
        tot_bullets = 0
        verbs = 0
        metrics = 0
        pat = re.compile(r'(\d+%|\$\d+|\d+x|\b\d{1,6}\b|increased|reduced|boosted|saved|scaled|optimized)', re.IGNORECASE)
        for exp in exps:
            b_list = exp.bullets_list()
            tot_bullets += len(b_list)
            for b in b_list:
                w = b.lower().split()
                if w and w[0] in STRONG_ACTION_VERBS:
                    verbs += 1
                if pat.search(b):
                    metrics += 1
        if tot_bullets >= 3:
            e_score += 5
        else:
            recommendations.append('Add more bullet points detailing your day-to-day achievements.')
        if verbs >= 2:
            e_score += 6
        elif verbs >= 1:
            e_score += 3
            recommendations.append('Begin bullet points with strong action verbs (e.g. Engineered, Spearheaded, Optimized).')
        else:
            recommendations.append('Use dynamic action verbs like Orchestrated, Optimized, Accelerated in experience bullets.')
        if metrics >= 2:
            e_score += 6
        elif metrics >= 1:
            e_score += 3
            recommendations.append('Include measurable metrics (percentages %, dollars $, or scale numbers) to prove impact.')
        else:
            recommendations.append('Recruiters favor quantifiable metrics. Add numbers, percentages, or scale.')
    else:
        recommendations.append('Add your Work Experience or internships.')
    e_score = min(e_score, 25)
    breakdown['experience'] = {'score': e_score, 'max': 25, 'label': 'Work Experience & STAR Impact'}
    score += e_score

    # 4. Core Skills (Max 20)
    sk_score = 0
    cats = list(resume.skill_categories.prefetch_related('skills').all())
    tot_skills = sum(c.skills.count() for c in cats)
    if tot_skills >= 8:
        sk_score += 15
    elif tot_skills >= 4:
        sk_score += 10
        recommendations.append('List at least 8-12 core skills relevant to your target role.')
    elif tot_skills > 0:
        sk_score += 5
        recommendations.append('Add more skills to match recruiter ATS keyword queries.')
    else:
        recommendations.append('Add a Skills section categorized into Technical, Tools, and Soft Skills.')
    if len(cats) >= 2:
        sk_score += 5
    elif cats:
        sk_score += 2
    sk_score = min(sk_score, 20)
    breakdown['skills'] = {'score': sk_score, 'max': 20, 'label': 'Skills & Keyword Coverage'}
    score += sk_score

    # 5. Education & Projects (Max 15)
    ep_score = 0
    if resume.educations.exists():
        ep_score += 7
    else:
        recommendations.append('Add your Education history.')
    if resume.projects.exists():
        ep_score += 5
    else:
        recommendations.append('Include technical projects showcasing relevant hands-on tools.')
    if resume.certifications.exists():
        ep_score += 3
    ep_score = min(ep_score, 15)
    breakdown['education_projects'] = {'score': ep_score, 'max': 15, 'label': 'Education & Projects'}
    score += ep_score

    # 6. ATS Layout & Formatting (Max 10)
    breakdown['formatting'] = {'score': 10, 'max': 10, 'label': 'ATS Parse Compatibility'}
    score += 10

    # Job Match & Keywords
    matched_kws = []
    missing_kws = []
    job_match_score = None
    all_text = ' '.join([
        resume.title, resume.target_role,
        pi.full_name if pi else '', pi.job_title if pi else '', pi.summary if pi else '',
        ' '.join(e.description for e in exps),
        ' '.join(s.name for c in cats for s in c.skills.all()),
        ' '.join(p.technologies + ' ' + p.description for p in resume.projects.all())
    ]).lower()

    if job_description and job_description.strip():
        job_kws = extract_keywords_from_text(job_description)
        if job_kws:
            for kw in job_kws:
                if re.search(r'\b' + re.escape(kw) + r'\b', all_text):
                    matched_kws.append(kw)
                else:
                    missing_kws.append(kw)
            tot_k = len(job_kws)
            job_match_score = int(round((len(matched_kws) / tot_k) * 100)) if tot_k > 0 else 100
            if missing_kws:
                recommendations.insert(0, f'Job Match: Missing keywords from job posting: {", ".join(missing_kws[:5])}.')
    else:
        matched_kws = extract_keywords_from_text(all_text)[:15]

    overall_score = min(100, max(0, score))
    resume.ats_score = overall_score
    resume.save(update_fields=['ats_score'])

    return {
        'overall_score': overall_score,
        'breakdown': breakdown,
        'recommendations': recommendations,
        'matched_keywords': matched_kws,
        'missing_keywords': missing_kws,
        'job_match_score': job_match_score,
    }
