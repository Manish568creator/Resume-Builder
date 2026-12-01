# ResumeCraft AI: Intelligent AI Resume Builder & ATS Optimization System

A full-featured web application built with **Python Django** and **SQL Database** (SQLite / PostgreSQL / MySQL) for building, customizing, and optimizing professional resumes for Applicant Tracking Systems (ATS).

---

## 🌟 Key Features

1. **User Authentication & Profiles**:
   - Secure sign-up, sign-in, and sign-out.
   - User profile management with personal target role and optional Google Gemini API key configuration.
   - Multi-resume management dashboard (Create, Edit, Duplicate, Delete, Preview, Print/PDF).

2. **Interactive Resume Builder & Live Preview**:
   - Split-screen workspace with live visual updates.
   - Modular tabbed sections:
     - Personal & Contact Details (Email, Phone, LinkedIn, GitHub, Portfolio)
     - Professional Summary
     - Work Experience with STAR method bullet points
     - Categorized Skills (Technical, Cloud, Tools, Soft Skills)
     - Projects with repository and live links
     - Certifications & Credentials
     - Custom Sections (Awards, Leadership, Languages)

3. **5 ATS-Compliant Resume Templates**:
   - **Modern**: Clean colored headers, pill tags, and professional layout.
   - **Minimalist**: High ATS-score single-column classic layout (recommended for large enterprise ATS).
   - **Executive**: Serif/sans hybrid with leadership-focused layout.
   - **Tech / Developer**: Monospace styling, GitHub badges, and tech stack tags.
   - **Creative**: Modern sidebar design with visual hierarchy.

4. **Applicant Tracking System (ATS) Diagnostic Scanner**:
   - Real-time **ATS Health Score (0–100%)** with category breakdown:
     - Header & Contact Info
     - Professional Summary Impact
     - Experience & Action Verbs (STAR method)
     - Skills & Keyword Coverage
     - Education & Projects
     - ATS Parse Compatibility
   - **Job Description Matcher**: Paste any target job description to instantly analyze match percentage, extract matched keywords, and uncover missing critical skills with a 1-click "Add to Skills" feature.

5. **AI Assistant (Dual-Engine)**:
   - **AI Summary Generator**: Crafts tailored 3-4 sentence elevator pitches based on role and skills.
   - **STAR Bullet Point Enhancer**: Rewrites raw bullet points into action-verb and metric-driven accomplishments.
   - **AI Skills Suggester**: Recommends top trending skills and tools for any job title.
   - **Offline & Online Support**: Works seamlessly offline out of the box with built-in heuristic algorithms, and supports live Google Gemini API when an API key is provided.

6. **Export & Sharing**:
   - Clean, ATS-compliant browser Print / Save to PDF (`@media print` formatted).
   - Public shareable link toggle (`/resumes/share/<slug>/`).
   - One-click duplicate/clone feature for tailoring resumes to different job openings.

---

## 🚀 Getting Started

### 1. Installation

```bash
cd C:\Users\gargm\.gemini\antigravity\scratch\django_resume_builder
pip install -r requirements.txt
```

### 2. Database Migration

```bash
python manage.py migrate
```

### 3. Run Development Server

```bash
python manage.py runserver
```

Open your browser and navigate to: **`http://127.0.0.1:8000/`**

---

## 🔑 Demo Credentials

A pre-loaded demonstration account with a sample resume is already configured:
- **Username**: `demo`
- **Password**: `demopassword123`

You can also create your own account at `/register/`. Every new user automatically receives a pre-filled, ATS-optimized starter resume to get started immediately.

---

## 📂 Project Architecture

```
django_resume_builder/
├── accounts/               # User authentication, profiles, dashboard
├── resumes/                # Resume data models, split-screen editor, templates
├── ats/                    # ATS scoring algorithm & job description matcher
├── ai_assistant/           # Dual-engine AI summary & STAR bullet enhancer
├── templates/              # Tailwind CSS UI templates & 5 resume designs
│   ├── base.html
│   ├── accounts/
│   ├── resumes/
│   └── ats/
├── static/                 # CSS & JavaScript utilities
├── manage.py
├── requirements.txt
└── db.sqlite3              # SQL database
```
