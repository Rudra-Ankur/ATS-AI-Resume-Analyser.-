"""Skill taxonomy and extraction."""
import re

SKILLS = {
    "language": ["python", "java", "c", "c++", "c#", "javascript", "typescript", "sql", "go",
                 "rust", "kotlin", "php", "r", "bash", "html", "css"],
    "framework": ["flask", "django", "fastapi", "spring boot", "spring", "react", "angular",
                  "node.js", "express", "streamlit", "pandas", "numpy", "scikit-learn",
                  "tensorflow", "pytorch", "spacy", "hibernate", "bootstrap", "tailwind"],
    "database": ["mysql", "postgresql", "mongodb", "sqlite", "oracle", "redis", "firebase"],
    "tool": ["git", "github", "docker", "kubernetes", "aws", "azure", "gcp", "linux", "jenkins",
             "postman", "jira", "ci/cd", "rest api", "tableau", "power bi", "excel"],
    "concept": ["machine learning", "deep learning", "nlp", "data structures", "algorithms",
                "oop", "dbms", "operating systems", "computer networks", "microservices",
                "data analysis", "agile"],
}
ALIASES = {"js": "javascript", "postgres": "postgresql", "node": "node.js", "ml": "machine learning",
           "k8s": "kubernetes", "restful": "rest api", "data structure": "data structures"}

ALL_SKILLS = {s: cat for cat, lst in SKILLS.items() for s in lst}


def _pattern(skill: str) -> re.Pattern:
    # lookarounds instead of \b so "c++", "c#", "node.js" match correctly
    return re.compile(r"(?<![\w+#])" + re.escape(skill) + r"(?![\w+#])", re.I)


_PATTERNS = {s: _pattern(s) for s in ALL_SKILLS}
_ALIAS_PATTERNS = {a: (_pattern(a), t) for a, t in ALIASES.items()}


def extract_skills(text: str) -> list[str]:
    found = {s for s, p in _PATTERNS.items() if p.search(text)}
    found |= {t for _, (p, t) in _ALIAS_PATTERNS.items() if p.search(text)}
    return sorted(found)


def categorize(skills: list[str]) -> dict:
    out = {}
    for s in skills:
        out.setdefault(ALL_SKILLS.get(s, "other"), []).append(s)
    return out
