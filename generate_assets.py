import os

# Base paths
ROOT_DIR = r"c:\Users\admin\mukesh1807r"
ICONS_DIR = os.path.join(ROOT_DIR, "icons")
BADGES_DIR = os.path.join(ROOT_DIR, "badges")
PROJECTS_DIR = os.path.join(ROOT_DIR, "projects")

# Ensure directories exist
for folder in [ICONS_DIR, BADGES_DIR, PROJECTS_DIR]:
    if not os.path.exists(folder):
        os.makedirs(folder)

# ----------------- Helper templates -----------------

def save_svg(filepath, content):
    with open(filepath, "w", encoding="utf-8") as f:
        f.write(content.strip())

# ----------------- Technology Icons (35 Icons) -----------------

icon_defs = {
    # 1. Python
    "python": """
    <path d="M 24,10 C 20,10 17,11 17,14 L 17,18 L 24,18 L 24,20 L 15,20 C 12,20 10,22 10,25 L 10,31 C 10,34 12,36 15,36 L 18,36 L 18,33 C 18,30 20,28 23,28 L 30,28 C 32,28 34,26 34,23 L 34,17 C 34,14 32,10 24,10 Z M 21,13 A 1.5,1.5 0 1,1 21.01,13 Z" fill="url(#neon-blue)" />
    <path d="M 24,38 C 28,38 31,37 31,34 L 31,30 L 24,30 L 24,28 L 33,28 C 36,28 38,26 38,23 L 38,17 C 38,14 36,12 33,12 L 30,12 L 30,15 C 30,18 28,20 25,20 L 18,20 C 16,20 14,22 14,25 L 14,31 C 14,34 16,38 24,38 Z M 27,35 A 1.5,1.5 0 1,1 27.01,35 Z" fill="url(#neon-purple)" />
    """,
    # 2. Django
    "django": """
    <path d="M 16,12 L 16,36 M 16,24 C 20,24 28,24 28,30 C 28,34 22,36 16,36 Z" stroke="url(#neon-blue)" stroke-width="3" stroke-linecap="round" fill="none" />
    <path d="M 30,20 C 30,32 30,36 26,36" stroke="url(#neon-purple)" stroke-width="3" stroke-linecap="round" fill="none" />
    """,
    # 3. JavaScript
    "javascript": """
    <rect x="10" y="10" width="28" height="28" rx="4" fill="rgba(251,191,36,0.1)" stroke="#F59E0B" stroke-width="1.5" />
    <text x="32" y="32" font-family="'Outfit', sans-serif" font-size="14" font-weight="800" fill="#F59E0B" text-anchor="end">JS</text>
    """,
    # 4. TypeScript
    "typescript": """
    <rect x="10" y="10" width="28" height="28" rx="4" fill="rgba(59,130,246,0.1)" stroke="#3B82F6" stroke-width="1.5" />
    <text x="32" y="32" font-family="'Outfit', sans-serif" font-size="14" font-weight="800" fill="#3B82F6" text-anchor="end">TS</text>
    """,
    # 5. HTML5
    "html5": """
    <path d="M 12,12 L 36,12 L 33,32 L 24,36 L 15,32 Z" fill="none" stroke="url(#neon-purple)" stroke-width="2.5" />
    <path d="M 24,16 L 17,16 L 18,22 L 24,22 L 24,27 L 20,25 L 19.5,21" stroke="#F8FAFC" stroke-width="2" stroke-linecap="round" fill="none" />
    <path d="M 24,16 L 31,16 L 30.5,22 L 24,22 L 24,27 L 28,25 L 28.5,21" stroke="url(#neon-blue)" stroke-width="2" stroke-linecap="round" fill="none" />
    """,
    # 6. CSS3
    "css3": """
    <path d="M 12,12 L 36,12 L 33,32 L 24,36 L 15,32 Z" fill="none" stroke="url(#neon-blue)" stroke-width="2.5" />
    <path d="M 24,16 L 18,16 L 19,26 L 24,28 M 24,22 L 30,22 L 29,29 L 24,31" stroke="url(#neon-purple)" stroke-width="2" stroke-linecap="round" fill="none" />
    """,
    # 7. React
    "react": """
    <ellipse cx="24" cy="24" rx="6" ry="18" fill="none" stroke="url(#neon-blue)" stroke-width="2" transform="rotate(30 24 24)"/>
    <ellipse cx="24" cy="24" rx="6" ry="18" fill="none" stroke="url(#neon-blue)" stroke-width="2" transform="rotate(90 24 24)"/>
    <ellipse cx="24" cy="24" rx="6" ry="18" fill="none" stroke="url(#neon-blue)" stroke-width="2" transform="rotate(150 24 24)"/>
    <circle cx="24" cy="24" r="3" fill="#06B6D4" />
    """,
    # 8. Next.js
    "nextjs": """
    <circle cx="24" cy="24" r="16" stroke="#F8FAFC" stroke-width="2" fill="none"/>
    <path d="M 16,30 L 27,15 M 27,15 L 27,27 M 27,18 L 32,30" stroke="#F8FAFC" stroke-width="2" stroke-linecap="round"/>
    """,
    # 9. Tailwind CSS
    "tailwindcss": """
    <path d="M 24,15 C 20,15 15,20 15,24 C 15,28 20,33 24,33 C 28,33 33,28 33,24 C 33,20 28,15 24,15 Z" fill="none" stroke="url(#neon-blue)" stroke-width="2" />
    <path d="M 24,19 C 22,19 19,21 19,24 C 19,27 22,29 24,29 C 26,29 29,27 29,24 C 29,21 26,19 24,19 Z" fill="none" stroke="url(#neon-purple)" stroke-width="2" />
    """,
    # 10. Bootstrap
    "bootstrap": """
    <rect x="10" y="10" width="28" height="28" rx="6" stroke="url(#neon-purple)" stroke-width="2" fill="none" />
    <text x="24" y="29" font-family="'Outfit', sans-serif" font-size="20" font-weight="bold" fill="#7C3AED" text-anchor="middle">B</text>
    """,
    # 11. Flask
    "flask": """
    <path d="M 20,12 L 28,12 M 24,12 L 24,18 L 14,32 C 12,35 14,38 18,38 L 30,38 C 34,38 36,35 34,32 L 24,18" stroke="url(#neon-blue)" stroke-width="2" stroke-linejoin="round" fill="none" />
    <line x1="17" y1="32" x2="31" y2="32" stroke="url(#neon-purple)" stroke-width="1.5" />
    """,
    # 12. FastAPI
    "fastapi": """
    <path d="M 12,24 L 24,12 L 36,24 L 24,36 Z" stroke="url(#neon-blue)" stroke-width="2" fill="none" />
    <path d="M 26,16 L 18,25 L 23,25 L 20,32 L 30,22 L 24,22 Z" fill="#06B6D4" />
    """,
    # 13. TensorFlow
    "tensorflow": """
    <path d="M 24,10 L 36,17 L 36,31 L 24,38 L 12,31 L 12,17 Z" stroke="url(#neon-purple)" stroke-width="2" fill="none"/>
    <path d="M 24,16 L 24,32 M 16,21 L 32,21" stroke="#06B6D4" stroke-width="2" />
    """,
    # 14. PyTorch
    "pytorch": """
    <path d="M 24,11 C 24,11 18,17 18,24 C 18,31 24,37 24,37" stroke="url(#neon-purple)" stroke-width="3" stroke-linecap="round" fill="none" />
    <path d="M 26,17 C 26,17 30,21 30,25 C 30,29 26,33 26,33" stroke="url(#neon-blue)" stroke-width="3" stroke-linecap="round" fill="none" />
    <circle cx="28" cy="25" r="2.5" fill="#3B82F6" />
    """,
    # 15. OpenCV
    "opencv": """
    <circle cx="24" cy="18" r="5" stroke="#EF4444" stroke-width="2" fill="none" />
    <circle cx="18" cy="28" r="5" stroke="#10B981" stroke-width="2" fill="none" />
    <circle cx="30" cy="28" r="5" stroke="#3B82F6" stroke-width="2" fill="none" />
    """,
    # 16. NumPy
    "numpy": """
    <path d="M 14,14 L 24,10 L 34,14 L 34,26 L 24,30 L 14,26 Z" stroke="url(#neon-blue)" stroke-width="2" fill="none" />
    <path d="M 24,10 L 24,30 M 14,20 L 34,20" stroke="rgba(255,255,255,0.2)" stroke-width="1" />
    """,
    # 17. Pandas
    "pandas": """
    <circle cx="18" cy="20" r="4" fill="#F8FAFC" />
    <circle cx="30" cy="20" r="4" fill="#F8FAFC" />
    <path d="M 12,28 C 12,24 16,22 24,22 C 32,22 36,24 36,28 C 36,32 32,34 24,34 C 16,34 12,32 12,28 Z" fill="none" stroke="url(#neon-blue)" stroke-width="2" />
    """,
    # 18. Scikit-learn
    "scikit-learn": """
    <circle cx="16" cy="24" r="4" fill="#F59E0B" />
    <circle cx="26" cy="16" r="5" fill="#3B82F6" />
    <circle cx="32" cy="30" r="6" fill="#7C3AED" />
    <line x1="16" y1="24" x2="26" y2="16" stroke="rgba(255,255,255,0.3)" stroke-width="1.5" />
    <line x1="26" y1="16" x2="32" y2="30" stroke="rgba(255,255,255,0.3)" stroke-width="1.5" />
    """,
    # 19. Git
    "git": """
    <path d="M 24,10 L 38,24 L 24,38 L 10,24 Z" fill="none" stroke="#EF4444" stroke-width="2" />
    <circle cx="24" cy="18" r="3.5" fill="#EF4444" />
    <circle cx="24" cy="30" r="3.5" fill="#EF4444" />
    <circle cx="31" cy="24" r="3.5" fill="#F8FAFC" />
    <line x1="24" y1="18" x2="24" y2="30" stroke="#EF4444" stroke-width="1.5" />
    <line x1="24" y1="24" x2="31" y2="24" stroke="#EF4444" stroke-width="1.5" />
    """,
    # 20. GitHub
    "github": """
    <path d="M24,10 C16.3,10 10,16.3 10,24 C10,30.2 14,35.4 19.6,37.3 C20.3,37.4 20.6,37 20.6,36.6 L 20.6,34 C16.7,34.8 15.9,32.3 15.9,32.3 C15.3,30.7 14.3,30.3 14.3,30.3 C13,29.4 14.4,29.4 14.4,29.4 C15.8,29.5 16.6,30.9 16.6,30.9 C17.9,33.1 20,32.4 20.8,32.1 C20.9,31.1 21.3,30.4 21.8,30 C18.7,29.6 15.4,28.4 15.4,23 C15.4,21.5 15.9,20.2 16.8,19.3 C16.7,18.9 16.2,17.5 17,15.6 C17,15.6 18.2,15.2 20.9,17.1 C22.1,16.8 23.3,16.6 24.6,16.6 C25.9,16.6 27.1,16.8 28.3,17.1 C31,15.2 32.2,15.6 32.2,15.6 C33,17.5 32.5,18.9 32.4,19.3 C33.3,20.2 33.8,21.5 33.8,23 C33.8,28.4 30.5,29.6 27.4,30 C27.9,30.4 28.3,31.2 28.3,32.4 L 28.3,36.6 C28.3,37 28.6,37.4 29.3,37.3 C34.9,35.4 39,30.2 39,24 C39,16.3 32.7,10 24,10 Z" fill="#F8FAFC" />
    """,
    # 21. Docker
    "docker": """
    <rect x="18" y="16" width="6" height="5" fill="#06B6D4" rx="1"/>
    <rect x="25" y="16" width="6" height="5" fill="#06B6D4" rx="1"/>
    <rect x="18" y="22" width="6" height="5" fill="#3B82F6" rx="1"/>
    <rect x="25" y="22" width="6" height="5" fill="#3B82F6" rx="1"/>
    <path d="M 12,28 C 12,34 20,36 24,36 C 36,36 38,28 38,28 L 12,28 Z" fill="none" stroke="url(#neon-blue)" stroke-width="2" />
    """,
    # 22. Linux
    "linux": """
    <path d="M 24,11 C 21,11 18,14 18,18 C 18,20 19,21 19,23 C 17,25 15,27 15,30 C 15,34 20,37 24,37 C 28,37 33,34 33,30 C 33,27 31,25 31,23 C 31,21 32,20 32,18 C 32,14 27,11 24,11 Z" fill="none" stroke="url(#neon-blue)" stroke-width="2" />
    <ellipse cx="21" cy="18" rx="2" ry="3" fill="#F59E0B" />
    <ellipse cx="27" cy="18" rx="2" ry="3" fill="#F59E0B" />
    <path d="M 22,23 L 26,23 L 24,25 Z" fill="#F59E0B" />
    """,
    # 23. VS Code
    "vscode": """
    <path d="M 12,24 L 20,14 L 36,32 L 28,36 Z" fill="none" stroke="url(#neon-blue)" stroke-width="2" />
    <path d="M 36,16 L 28,12 L 12,24 L 20,28 Z" fill="none" stroke="url(#neon-purple)" stroke-width="2" />
    """,
    # 24. PostgreSQL
    "postgresql": """
    <path d="M 14,16 C 14,16 16,12 24,12 C 32,12 34,18 34,22 C 34,30 26,34 24,36 L 20,30" stroke="url(#neon-blue)" stroke-width="2" stroke-linecap="round" fill="none" />
    <path d="M 14,24 C 14,24 16,28 22,28" stroke="url(#neon-purple)" stroke-width="1.5" stroke-linecap="round" fill="none" />
    <circle cx="20" cy="20" r="2" fill="#3B82F6" />
    """,
    # 25. MySQL
    "mysql": """
    <path d="M 12,28 C 12,20 18,14 26,14 C 32,14 36,20 36,24 C 36,28 32,32 26,34 C 24,34 20,34 16,36" stroke="url(#neon-blue)" stroke-width="2.5" stroke-linecap="round" fill="none" />
    <path d="M 28,18 C 28,18 32,20 32,22" stroke="url(#neon-purple)" stroke-width="2" stroke-linecap="round" />
    """,
    # 26. SQLite
    "sqlite": """
    <path d="M 12,14 L 36,14 C 36,14 38,20 38,24 C 38,30 32,34 24,34 C 16,34 10,30 10,24 C 10,20 12,14 12,14 Z" stroke="url(#neon-blue)" stroke-width="2" fill="none" />
    <text x="24" y="27" font-family="monospace" font-size="10" font-weight="bold" fill="#3B82F6" text-anchor="middle">SQL</text>
    """,
    # 27. MongoDB
    "mongodb": """
    <path d="M 24,10 C 24,10 16,16 16,26 C 16,34 21,38 24,38 C 27,38 32,34 32,26 C 32,16 24,10 24,10 Z" fill="none" stroke="url(#neon-blue)" stroke-width="2" />
    <path d="M 24,10 L 24,38" stroke="url(#neon-purple)" stroke-width="1.5" />
    """,
    # 28. AWS
    "aws": """
    <path d="M 14,32 C 16,35 24,37 34,32" stroke="#F59E0B" stroke-width="2.5" stroke-linecap="round" fill="none" />
    <path d="M 31,34 L 35,31 L 30,30 Z" fill="#F59E0B" />
    <text x="24" y="24" font-family="'Outfit', sans-serif" font-size="12" font-weight="bold" fill="#F8FAFC" text-anchor="middle">aws</text>
    """,
    # 29. Azure
    "azure": """
    <path d="M 12,34 L 20,12 L 28,24 Z" fill="none" stroke="url(#neon-blue)" stroke-width="2" />
    <path d="M 20,12 L 36,34 L 28,24 Z" fill="none" stroke="url(#neon-purple)" stroke-width="2" />
    """,
    # 30. Google Cloud
    "googlecloud": """
    <path d="M 24,12 L 34,18 L 34,30 L 24,36 L 14,30 L 14,18 Z" stroke="url(#neon-blue)" stroke-width="2" fill="none" />
    <circle cx="24" cy="24" r="4" fill="#7C3AED" />
    <line x1="24" y1="12" x2="24" y2="20" stroke="rgba(255,255,255,0.3)" stroke-width="1.5" />
    <line x1="14" y1="30" x2="20" y2="26" stroke="rgba(255,255,255,0.3)" stroke-width="1.5" />
    <line x1="34" y1="30" x2="28" y2="26" stroke="rgba(255,255,255,0.3)" stroke-width="1.5" />
    """,
    # 31. Vercel
    "vercel": """
    <polygon points="24,12 38,34 10,34" stroke="#F8FAFC" stroke-width="2.5" fill="none" />
    """,
    # 32. Netlify
    "netlify": """
    <path d="M 12,24 L 24,12 L 36,24 M 24,12 L 24,36" stroke="url(#neon-blue)" stroke-width="2" fill="none" />
    <circle cx="12" cy="24" r="3" fill="#3B82F6" />
    <circle cx="36" cy="24" r="3" fill="#06B6D4" />
    <circle cx="24" cy="36" r="3" fill="#7C3AED" />
    """,
    # 33. Figma
    "figma": """
    <path d="M 18,16 A 4,4 0 0,1 22,20 L 22,24 L 18,24 A 4,4 0 0,1 18,16 Z M 26,16 A 4,4 0 0,1 30,20 A 4,4 0 0,1 26,24 Z M 18,24 L 22,24 L 22,28 A 4,4 0 0,1 18,28 Z M 26,24 L 30,24 L 30,28 A 4,4 0 0,1 26,28 Z" fill="none" stroke="url(#neon-purple)" stroke-width="1.5" />
    <circle cx="20" cy="20" r="2" fill="#7C3AED" />
    <circle cx="28" cy="20" r="2" fill="#3B82F6" />
    """,
    # 34. Notion
    "notion": """
    <rect x="12" y="12" width="24" height="24" rx="4" stroke="#F8FAFC" stroke-width="2" fill="none" />
    <path d="M 16,30 L 16,16 L 20,16 L 28,26 L 28,16 M 20,16 L 28,26" stroke="url(#neon-blue)" stroke-width="2" stroke-linecap="round" fill="none"/>
    """,
    # 35. Jupyter
    "jupyter": """
    <circle cx="24" cy="24" r="6" fill="#F59E0B" />
    <ellipse cx="24" cy="24" rx="16" ry="4" stroke="url(#neon-blue)" stroke-width="2" fill="none" transform="rotate(-30 24 24)" />
    <circle cx="12" cy="18" r="2.5" fill="#EF4444" />
    <circle cx="36" cy="30" r="2.5" fill="#3B82F6" />
    """
}

for name, body in icon_defs.items():
    icon_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 48 48" width="100%" height="100%">
  <defs>
    <linearGradient id="neon-blue" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#06B6D4" />
      <stop offset="100%" stop-color="#3B82F6" />
    </linearGradient>
    <linearGradient id="neon-purple" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#7C3AED" />
      <stop offset="100%" stop-color="#3B82F6" />
    </linearGradient>
  </defs>
  <rect x="2" y="2" width="44" height="44" rx="10" fill="#161B22" stroke="rgba(255,255,255,0.06)" stroke-width="1.2" />
  <rect x="3" y="3" width="42" height="42" rx="9" fill="none" stroke="url(#neon-blue)" stroke-width="0.8" opacity="0.4" />
{body}
</svg>"""
    save_svg(os.path.join(ICONS_DIR, f"{name}.svg"), icon_content)

print("Generated 35 Technology Icons.")

# ----------------- Glassmorphism Badges (14 Badges) -----------------

badge_list = [
    ("AI Engineer", "ai_engineer", "A"),
    ("Machine Learning", "machine_learning", "ML"),
    ("Deep Learning", "deep_learning", "DL"),
    ("Computer Vision", "computer_vision", "CV"),
    ("Python Developer", "python_developer", "Py"),
    ("Full Stack Dev", "full_stack_developer", "FS"),
    ("Open Source", "open_source", "OS"),
    ("Problem Solver", "problem_solver", "PS"),
    ("Django Expert", "django_expert", "Dj"),
    ("Generative AI", "generative_ai", "Gen"),
    ("NLP Expert", "nlp", "LP"),
    ("Cloud Computing", "cloud_computing", "CC"),
    ("Student Dev", "student_developer", "SD"),
    ("Hackathon Winner", "hackathon", "HW")
]

for label, filename, short_code in badge_list:
    badge_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 180 36" width="100%" height="100%">
  <defs>
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@600;800&amp;display=swap');
      .badge-text {{
        font-family: 'Outfit', sans-serif;
        font-weight: 800;
        font-size: 11px;
        fill: #F8FAFC;
        letter-spacing: 0.8px;
        text-transform: uppercase;
      }}
      .badge-short {{
        font-family: 'Outfit', sans-serif;
        font-weight: 800;
        font-size: 10px;
        fill: #06B6D4;
      }}
    </style>
    <linearGradient id="badge-bg" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="rgba(22, 27, 34, 0.8)" />
      <stop offset="100%" stop-color="rgba(13, 17, 23, 0.9)" />
    </linearGradient>
    <linearGradient id="neon-border" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#7C3AED" />
      <stop offset="100%" stop-color="#06B6D4" />
    </linearGradient>
  </defs>
  <!-- Main Badge Glass capsule -->
  <rect x="2" y="2" width="176" height="32" rx="16" fill="url(#badge-bg)" stroke="url(#neon-border)" stroke-width="1.5" />
  
  <!-- Left-side decorative mini circular seal -->
  <circle cx="18" cy="18" r="10" fill="rgba(6, 182, 212, 0.15)" stroke="#06B6D4" stroke-width="1" />
  <text x="18" y="21" class="badge-short" text-anchor="middle">{short_code}</text>

  <!-- Label -->
  <text x="36" y="22" class="badge-text">{label}</text>
  
  <!-- Accent micro light streak on the right edge -->
  <circle cx="168" cy="18" r="2.5" fill="#7C3AED" />
</svg>"""
    save_svg(os.path.join(BADGES_DIR, f"{filename}.svg"), badge_content)

print("Generated 14 Badges.")

# ----------------- Project Placeholders (6 Browser Mockups) -----------------

project_list = [
    # 1. SmartQ Clone
    ("SmartQ Clone", "smartq_clone", "Smart Queue &amp; Ticketing System", "Active Tickets: 18 | Wait Time: 4.5m", "#06B6D4"),
    # 2. AI Resume Analyzer
    ("AI Resume Analyzer", "ai_resume_analyzer", "Resume Parser &amp; Job Matcher", "Overall Match Rating: 94% | PDF parsed", "#7C3AED"),
    # 3. Eye Controlled Mouse
    ("Eye Controlled Mouse", "eye_controlled_mouse", "Facial Mapping Cursor Controller", "FPS: 60 | Calibration: Complete", "#3B82F6"),
    # 4. Voice Assistant
    ("Voice Assistant", "voice_assistant", "Conversational AI Sound Wave Analyzer", "Mic state: Listening... | Intent found", "#EF4444"),
    # 5. Portfolio Website
    ("Portfolio Website", "portfolio_website", "Mukesh R Personal Portfolio Hub", "Theme: Cyberpunk Glassmorphism | Responsive", "#06B6D4"),
    # 6. Restaurant Booking System
    ("Restaurant Booking System", "restaurant_booking_system", "Automated Seat &amp; Dining Planner", "Tables Reserve Grid: 84% Capacity", "#10B981")
]

for title, filename, desc, status, color in project_list:
    project_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 400" width="100%" height="100%">
  <defs>
    <style>
      @import url('https://fonts.googleapis.com/css2?family=Outfit:wght@400;600;800&amp;family=JetBrains+Mono&amp;display=swap');
      .win-title {{
        font-family: 'Outfit', sans-serif;
        font-weight: 600;
        font-size: 11px;
        fill: #94A3B8;
        letter-spacing: 0.5px;
      }}
      .proj-title {{
        font-family: 'Outfit', sans-serif;
        font-weight: 800;
        font-size: 26px;
        fill: #F8FAFC;
      }}
      .proj-desc {{
        font-family: 'Outfit', sans-serif;
        font-weight: 400;
        font-size: 14px;
        fill: #94A3B8;
      }}
      .proj-mono {{
        font-family: 'JetBrains Mono', monospace;
        font-size: 11px;
        fill: {color};
      }}
    </style>
    
    <linearGradient id="window-bg" x1="0%" y1="0%" x2="0%" y2="100%">
      <stop offset="0%" stop-color="#161B22" />
      <stop offset="100%" stop-color="#0D1117" />
    </linearGradient>

    <linearGradient id="accent-grad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{color}" />
      <stop offset="100%" stop-color="#3B82F6" />
    </linearGradient>

    <filter id="neon-glow" x="-10%" y="-10%" width="120%" height="120%">
      <feGaussianBlur stdDeviation="10" result="blur" />
      <feMerge>
        <feMergeNode in="blur" />
        <feMergeNode in="SourceGraphic" />
      </feMerge>
    </filter>
  </defs>

  <!-- Ambient Border Glow -->
  <rect x="5" y="5" width="590" height="390" rx="16" fill="none" stroke="{color}" stroke-width="1.5" opacity="0.3" filter="url(#neon-glow)" />

  <!-- Outer Window Frame -->
  <rect x="10" y="10" width="580" height="380" rx="14" fill="url(#window-bg)" stroke="rgba(255, 255, 255, 0.08)" stroke-width="1.5" />

  <!-- Browser Title Bar -->
  <path d="M 10,24 A 14,14 0 0,1 24,10 L 576,10 A 14,14 0 0,1 590,24 L 590,45 L 10,45 Z" fill="#161B22" />
  
  <!-- Window Circles (Red, Yellow, Green) -->
  <circle cx="30" cy="27" r="5" fill="#EF4444" />
  <circle cx="45" cy="27" r="5" fill="#F59E0B" />
  <circle cx="60" cy="27" r="5" fill="#10B981" />
  
  <!-- Address Bar -->
  <rect x="90" y="18" width="400" height="18" rx="9" fill="#0D1117" stroke="rgba(255, 255, 255, 0.05)" stroke-width="1" />
  <text x="290" y="30" class="win-title" text-anchor="middle">https://mukesh1807r.dev/projects/{filename}</text>

  <!-- Separator -->
  <line x1="10" y1="45" x2="590" y2="45" stroke="rgba(255, 255, 255, 0.06)" stroke-width="1.5" />

  <!-- Window Content Dashboard -->
  <!-- Left Side: Graphic Element Mock -->
  <g transform="translate(40, 80)">
    <!-- Dashboard Widget Glass Panel -->
    <rect x="0" y="0" width="220" height="260" rx="12" fill="rgba(255,255,255,0.02)" stroke="rgba(255, 255, 255, 0.06)" stroke-width="1" />
    
    <!-- Mini charts representation inside widget -->
    <circle cx="110" cy="100" r="60" fill="none" stroke="rgba(255,255,255,0.05)" stroke-width="8" />
    <circle cx="110" cy="100" r="60" fill="none" stroke="url(#accent-grad)" stroke-width="8" stroke-linecap="round" stroke-dasharray="280 380" />
    <text x="110" y="105" font-family="'Outfit', sans-serif" font-size="20" font-weight="bold" fill="#F8FAFC" text-anchor="middle">94%</text>
    <text x="110" y="125" font-family="'Outfit', sans-serif" font-size="10" fill="#94A3B8" text-anchor="middle">efficiency</text>

    <!-- Grid bars -->
    <rect x="25" y="195" width="170" height="12" rx="6" fill="#0D1117" />
    <rect x="25" y="195" width="140" height="12" rx="6" fill="{color}" opacity="0.8" />
    
    <rect x="25" y="220" width="170" height="12" rx="6" fill="#0D1117" />
    <rect x="25" y="220" width="90" height="12" rx="6" fill="#3B82F6" opacity="0.8" />
  </g>

  <!-- Right Side: Project Info -->
  <g transform="translate(300, 110)">
    <text x="0" y="25" class="proj-title">{title}</text>
    <text x="0" y="60" class="proj-desc">{desc}</text>
    
    <rect x="0" y="90" width="250" height="40" rx="8" fill="rgba(255,255,255,0.03)" stroke="rgba(255, 255, 255, 0.05)" stroke-width="1" />
    <text x="15" y="114" class="proj-mono">{status}</text>
    
    <!-- Code layout mock lines -->
    <g transform="translate(0, 160)" stroke-width="2" stroke-linecap="round" opacity="0.4">
      <line x1="0" y1="5" x2="180" y2="5" stroke="#94A3B8" />
      <line x1="0" y1="20" x2="230" y2="20" stroke="#94A3B8" />
      <line x1="0" y1="35" x2="120" y2="35" stroke="{color}" />
      <line x1="0" y1="50" x2="190" y2="50" stroke="#94A3B8" />
      <line x1="0" y1="65" x2="80" y2="65" stroke="#94A3B8" />
    </g>
  </g>

  <!-- Accent bottom corner lights -->
  <circle cx="560" cy="360" r="3" fill="{color}" filter="url(#neon-glow)" />
</svg>"""
    save_svg(os.path.join(PROJECTS_DIR, f"{filename}.svg"), project_content)

print("Generated 6 Project Placeholders.")
print("All assets successfully written to directories.")
