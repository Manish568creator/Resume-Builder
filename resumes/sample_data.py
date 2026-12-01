from .models import (
    Resume, PersonalInfo, WorkExperience, Education,
    SkillCategory, Skill, Project, Certification, CustomSection, CustomItem
)

def seed_sample_resume(user):
    resume = Resume.objects.create(
        user=user,
        title="Full Stack Software Engineer Resume",
        target_role="Full Stack Developer",
        template="modern",
        color_scheme="blue",
        font_family="inter",
        spacing="normal",
        is_public=False,
        ats_score=88,
    )

    PersonalInfo.objects.create(
        resume=resume,
        full_name=f"{user.first_name} {user.last_name}".strip() or "Alex Rivera",
        job_title="Senior Full Stack Software Engineer",
        email=user.email or "alex.rivera@example.com",
        phone="+1 (555) 234-5678",
        location="San Francisco, CA",
        website="https://alexrivera.dev",
        linkedin="https://linkedin.com/in/alex-rivera-dev",
        github="https://github.com/alexrivera",
        summary="Results-driven Full Stack Engineer with 4+ years of experience designing and deploying scalable web applications in Python, Django, and React. Passionate about building resilient microservices, optimizing database performance, and architecting seamless user experiences. Proven track record of boosting system throughput by 38% while reducing operational latency across high-traffic platforms."
    )

    WorkExperience.objects.create(
        resume=resume,
        company="TechCorp Solutions",
        position="Senior Software Engineer",
        location="San Francisco, CA",
        start_date="Jun 2022",
        end_date="Present",
        is_current=True,
        description="""Spearheaded migration of legacy monolithic backend to modular Django REST microservices, cutting response latency by 45% across 250k+ daily users.
Architected high-throughput asynchronous task pipelines using Celery and Redis, reducing data processing bottlenecks by 60%.
Engineered modern responsive dashboard in React 18, TypeScript, and Tailwind CSS, improving user task completion speed by 35%.
Mentored 5 junior and mid-level engineers in test-driven development (TDD), automated CI/CD workflows, and code review best practices.""",
        order=1
    )

    WorkExperience.objects.create(
        resume=resume,
        company="Nexora Media Inc.",
        position="Full Stack Developer",
        location="Austin, TX",
        start_date="Aug 2020",
        end_date="May 2022",
        is_current=False,
        description="""Developed and maintained scalable RESTful APIs with Python, Django, and PostgreSQL handling $1.2M in monthly e-commerce transactions.
Optimized complex SQL queries and database indexes, accelerating database query speeds by 40%.
Integrated Stripe and PayPal checkout webhooks with 99.98% reliability and idempotent transaction handling.
Automated containerized staging deployments with Docker and GitHub Actions, cutting release cycles from 2 weeks to 3 days.""",
        order=2
    )

    Education.objects.create(
        resume=resume,
        institution="University of California, Berkeley",
        degree="Bachelor of Science",
        field_of_study="Computer Science",
        location="Berkeley, CA",
        start_date="2016",
        end_date="2020",
        is_current=False,
        gpa="3.85 / 4.0",
        highlights="""Dean's Honors List (6 consecutive semesters)
Relevant Coursework: Distributed Systems, Database Management Systems, Software Engineering, Algorithms & Data Structures""",
        order=1
    )

    cat1 = SkillCategory.objects.create(resume=resume, name="Programming Languages & Frameworks", order=1)
    Skill.objects.create(category=cat1, name="Python", level="expert", order=1)
    Skill.objects.create(category=cat1, name="Django / DRF", level="expert", order=2)
    Skill.objects.create(category=cat1, name="JavaScript (ES6+)", level="advanced", order=3)
    Skill.objects.create(category=cat1, name="TypeScript", level="advanced", order=4)
    Skill.objects.create(category=cat1, name="React.js", level="advanced", order=5)
    Skill.objects.create(category=cat1, name="FastAPI", level="intermediate", order=6)

    cat2 = SkillCategory.objects.create(resume=resume, name="Databases & Cloud Infrastructure", order=2)
    Skill.objects.create(category=cat2, name="PostgreSQL / SQL", level="expert", order=1)
    Skill.objects.create(category=cat2, name="Redis", level="advanced", order=2)
    Skill.objects.create(category=cat2, name="Docker", level="advanced", order=3)
    Skill.objects.create(category=cat2, name="AWS (S3, EC2, RDS)", level="intermediate", order=4)
    Skill.objects.create(category=cat2, name="CI/CD Pipelines", level="advanced", order=5)
    Skill.objects.create(category=cat2, name="Git & GitHub", level="expert", order=6)

    Project.objects.create(
        resume=resume,
        title="ResumeCraft AI Platform",
        role="Lead Architect & Developer",
        live_url="https://resumecraft.example.com",
        repo_url="https://github.com/alexrivera/resumecraft-ai",
        technologies="Django, Python, SQLite/PostgreSQL, Tailwind CSS, Gemini API",
        description="""Architected end-to-end AI-powered resume builder and ATS analyzer with real-time scoring and job keyword matching.
Implemented dual-engine AI bullet enhancement and automated PDF export with 100% ATS-friendly parsing structure.
Built interactive live preview system with 5 responsive templates and dynamic theme customization.""",
        order=1
    )

    Project.objects.create(
        resume=resume,
        title="CloudScale Microservices Monitor",
        role="Open Source Creator",
        live_url="https://cloudscale.example.com",
        repo_url="https://github.com/alexrivera/cloudscale-monitor",
        technologies="Python, FastAPI, Redis, Docker, Chart.js",
        description="""Engineered real-time server health and metric monitoring tool tracking CPU, memory, and API response percentiles across 100+ servers.
Garnered 450+ GitHub stars with active community adoption across dev teams.""",
        order=2
    )

    Certification.objects.create(
        resume=resume,
        name="AWS Certified Solutions Architect – Associate",
        issuer="Amazon Web Services",
        issue_date="Sep 2023",
        expiry_date="Sep 2026",
        credential_id="AWS-ARC-892301",
        credential_url="https://aws.amazon.com/verification",
        order=1
    )

    cs = CustomSection.objects.create(resume=resume, title="Honors & Leadership", order=1)
    CustomItem.objects.create(
        section=cs,
        title="1st Place Winner – Silicon Valley Hackathon",
        subtitle="FinTech Innovation Track",
        date="2023",
        description="Led a team of 4 engineers to build a fraud detection microservice under 36 hours.",
        order=1
    )

    return resume
