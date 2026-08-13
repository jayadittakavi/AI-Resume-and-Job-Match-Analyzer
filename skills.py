"""
Skills Module
Maintains a curated, configurable catalog of technical skills and provides
extraction and comparison utilities.
"""

import re
from typing import List, Dict, Set, Any


# Configurable default skill database categorized for rich UI breakdown
DEFAULT_SKILL_CATEGORIES: Dict[str, List[str]] = {
    "Programming Languages": [
        "Python",
        "Java",
        "C++",
        "C#",
        "C",
        "R",
        "Go",
        "Rust",
        "JavaScript",
        "TypeScript",
        "PHP",
        "Ruby",
        "Kotlin",
        "Swift",
        "Scala",
        "SQL",
        "Bash",
        "Shell",
    ],
    "Data Science & AI / ML": [
        "Pandas",
        "NumPy",
        "Scikit-learn",
        "TensorFlow",
        "PyTorch",
        "Keras",
        "OpenCV",
        "NLP",
        "Natural Language Processing",
        "Computer Vision",
        "Machine Learning",
        "Deep Learning",
        "Data Analysis",
        "Data Visualization",
        "Matplotlib",
        "Seaborn",
        "Hugging Face",
        "LLM",
        "GenAI",
        "Statistics",
        "Feature Engineering",
        "XGBoost",
        "LightGBM",
    ],
    "Web & Backend Frameworks": [
        "FastAPI",
        "Flask",
        "Django",
        "React",
        "Node.js",
        "Express",
        "Angular",
        "Vue.js",
        "Next.js",
        "Spring Boot",
        "REST API",
        "GraphQL",
        "HTML",
        "CSS",
        "Tailwind CSS",
        "Streamlit",
    ],
    "Cloud & DevOps": [
        "AWS",
        "Azure",
        "GCP",
        "Google Cloud",
        "Docker",
        "Kubernetes",
        "CI/CD",
        "Git",
        "GitHub",
        "GitLab",
        "Linux",
        "Terraform",
        "Ansible",
        "Jenkins",
        "Nginx",
    ],
    "Databases & Big Data": [
        "PostgreSQL",
        "MySQL",
        "MongoDB",
        "Redis",
        "SQLite",
        "Cassandra",
        "Elasticsearch",
        "Spark",
        "Apache Spark",
        "Hadoop",
        "Kafka",
        "Snowflake",
        "BigQuery",
        "Tableau",
        "Power BI",
        "Excel",
    ],
}


def get_default_skills_list() -> List[str]:
    """
    Returns a flat list of all default technical skills.
    """
    all_skills = []
    for skills in DEFAULT_SKILL_CATEGORIES.values():
        all_skills.extend(skills)
    # Deduplicate while preserving order
    seen = set()
    return [s for s in all_skills if not (s.lower() in seen or seen.add(s.lower()))]


def get_skill_category_map() -> Dict[str, str]:
    """
    Returns a lookup mapping skill name (lowercase) to its category.
    """
    category_map = {}
    for category, skills in DEFAULT_SKILL_CATEGORIES.items():
        for skill in skills:
            category_map[skill.lower()] = category
    return category_map


def _create_skill_pattern(skill: str) -> re.Pattern:
    """
    Creates a regex pattern for robust skill matching with word boundaries.
    Handles special symbols like C++, C#, .NET, CI/CD, and hyphenated variations.
    """
    escaped = re.escape(skill.lower())

    # Special handling for common aliases/patterns
    if skill.lower() in ["c++", "c#", ".net"]:
        pattern = r"(?<!\w)" + escaped + r"(?!\w)"
    elif skill.lower() == "c":
        # Match isolated "c" language without matching single letters in ordinary words
        pattern = r"(?<!\w)c(?!\w|\+|\#)"
    elif skill.lower() == "r":
        # Match "r" language in programming context
        pattern = r"(?<!\w)r(?!\w)"
    elif "-" in skill:
        # Match either "scikit-learn" or "scikit learn"
        space_var = skill.lower().replace("-", r"[\s\-]")
        pattern = r"\b" + space_var + r"\b"
    elif " " in skill:
        # Match variations with space or hyphen
        var = re.escape(skill.lower()).replace(r"\ ", r"[\s\-]")
        pattern = r"\b" + var + r"\b"
    else:
        pattern = r"\b" + escaped + r"\b"

    return re.compile(pattern, re.IGNORECASE)


def extract_skills(text: str, skill_list: List[str] = None) -> List[str]:
    """
    Extracts identified technical skills from the given text against a skill list.

    Parameters:
        text (str): Input text (resume or job description).
        skill_list (list[str], optional): Custom list of skills. Defaults to standard catalog.

    Returns:
        list[str]: Sorted list of unique matched skills with proper casing.
    """
    if not text:
        return []

    if skill_list is None:
        skill_list = get_default_skills_list()

    matched_skills = []
    cleaned_lower = text.lower()

    for skill in skill_list:
        pattern = _create_skill_pattern(skill)
        if pattern.search(cleaned_lower):
            matched_skills.append(skill)

    # Sort alphabetically
    return sorted(list(set(matched_skills)), key=lambda s: s.lower())


def compare_skills(resume_skills: List[str], job_skills: List[str]) -> Dict[str, Any]:
    """
    Compares resume skills against job description skills.

    Parameters:
        resume_skills (list[str]): Skills found in the resume.
        job_skills (list[str]): Skills found in the job description.

    Returns:
        dict:
            - matching_skills: Skills present in both resume and JD.
            - missing_skills: Skills present in JD but absent in resume.
            - extra_skills: Skills present in resume but not requested in JD.
            - match_ratio: Percentage of JD skills satisfied (0 to 100).
    """
    resume_set = {s.lower(): s for s in resume_skills}
    job_set = {s.lower(): s for s in job_skills}

    matching = [job_set[k] for k in job_set if k in resume_set]
    missing = [job_set[k] for k in job_set if k not in resume_set]
    extra = [resume_set[k] for k in resume_set if k not in job_set]

    # Calculate skill match ratio
    if len(job_skills) > 0:
        match_ratio = round((len(matching) / len(job_skills)) * 100, 1)
    else:
        match_ratio = 100.0 if len(resume_skills) > 0 else 0.0

    return {
        "matching_skills": sorted(matching, key=lambda s: s.lower()),
        "missing_skills": sorted(missing, key=lambda s: s.lower()),
        "extra_skills": sorted(extra, key=lambda s: s.lower()),
        "match_ratio": match_ratio,
        "total_job_skills_count": len(job_skills),
        "total_resume_skills_count": len(resume_skills),
    }
