"""
Matcher Module
Calculates semantic similarity between Resume and Job Description using TF-IDF and Cosine Similarity,
computes skill alignment scores, and generates smart, actionable recommendations.
"""

from typing import Dict, List, Any, Tuple
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def compute_tfidf_similarity(
    resume_clean_text: str,
    job_clean_text: str,
    ngram_range: Tuple[int, int] = (1, 2),
    use_stopwords: bool = True,
) -> Dict[str, Any]:
    """
    Calculates TF-IDF Cosine Similarity between resume text and job description text.

    Parameters:
        resume_clean_text (str): Cleaned resume text.
        job_clean_text (str): Cleaned job description text.
        ngram_range (tuple): N-gram range for TF-IDF (default: (1, 2) for unigrams & bigrams).
        use_stopwords (bool): Whether to filter out standard English stop words.

    Returns:
        dict:
            - similarity_score (float): Raw cosine similarity (0.0 to 1.0)
            - match_percentage (float): Cosine similarity as percentage (0.0% to 100.0%)
            - top_matching_keywords (list of dicts): Overlapping terms with weights
            - total_vocabulary_size (int): Number of unique TF-IDF features
    """
    if not resume_clean_text.strip() or not job_clean_text.strip():
        return {
            "similarity_score": 0.0,
            "match_percentage": 0.0,
            "top_matching_keywords": [],
            "total_vocabulary_size": 0,
        }

    stop_words_param = "english" if use_stopwords else None

    # Initialize TF-IDF Vectorizer
    vectorizer = TfidfVectorizer(
        stop_words=stop_words_param,
        ngram_range=ngram_range,
        min_df=1,
        sublinear_tf=True,
    )

    documents = [resume_clean_text, job_clean_text]

    try:
        tfidf_matrix = vectorizer.fit_transform(documents)
    except ValueError:
        # Fallback if document is only stop words
        return {
            "similarity_score": 0.0,
            "match_percentage": 0.0,
            "top_matching_keywords": [],
            "total_vocabulary_size": 0,
        }

    # Compute pairwise cosine similarity between document 0 (resume) and document 1 (job)
    sim_matrix = cosine_similarity(tfidf_matrix[0:1], tfidf_matrix[1:2])
    raw_score = float(sim_matrix[0][0])
    match_percentage = round(raw_score * 100, 2)

    # Extract top overlapping keywords based on TF-IDF product
    feature_names = np.array(vectorizer.get_feature_names_out())
    resume_vector = tfidf_matrix[0].toarray()[0]
    job_vector = tfidf_matrix[1].toarray()[0]

    # Term overlap importance = elementwise product of TF-IDF scores
    overlap_weights = resume_vector * job_vector
    nonzero_indices = np.where(overlap_weights > 0)[0]

    top_keywords = []
    if len(nonzero_indices) > 0:
        sorted_indices = nonzero_indices[np.argsort(-overlap_weights[nonzero_indices])]
        for idx in sorted_indices[:20]:
            term = str(feature_names[idx])
            r_val = round(float(resume_vector[idx]), 3)
            j_val = round(float(job_vector[idx]), 3)
            overlap_val = round(float(overlap_weights[idx]), 4)
            top_keywords.append({
                "term": term,
                "resume_tfidf": r_val,
                "job_tfidf": j_val,
                "overlap_score": overlap_val,
            })

    return {
        "similarity_score": round(raw_score, 4),
        "match_percentage": match_percentage,
        "top_matching_keywords": top_keywords,
        "total_vocabulary_size": len(feature_names),
    }


def calculate_composite_match_score(
    tfidf_similarity_score: float,
    skill_match_ratio: float,
    tfidf_weight: float = 0.4,
    skill_weight: float = 0.6,
) -> float:
    """
    Computes a balanced overall match score combining semantic TF-IDF cosine similarity
    and explicit skill coverage.
    """
    # Scale cosine similarity (which typically ranges 0.2-0.8 for full resumes) to a percentage
    tfidf_pct = tfidf_similarity_score * 100.0
    composite = (tfidf_pct * tfidf_weight) + (skill_match_ratio * skill_weight)
    return round(min(max(composite, 0.0), 100.0), 1)


def get_match_grade(score: float) -> Dict[str, str]:
    """
    Returns a qualitative tier, color, and summary for a given percentage score.
    """
    if score >= 75.0:
        return {
            "tier": "Strong Match",
            "badge": "<i class=\"fa-solid fa-circle-check\"></i> Excellent Alignment",
            "color": "#10B981",  # Emerald Green
            "summary": "Your profile demonstrates strong alignment with the target role and covers the majority of core requirements.",
        }
    elif score >= 55.0:
        return {
            "tier": "Good Match",
            "badge": "<i class=\"fa-solid fa-circle-check\"></i> Good Alignment",
            "color": "#3B82F6",  # Blue
            "summary": "Solid foundation! Addressing a few missing skills and aligning keywords will substantially improve your match rate.",
        }
    elif score >= 35.0:
        return {
            "tier": "Moderate Match",
            "badge": "<i class=\"fa-solid fa-circle-exclamation\"></i> Moderate Alignment",
            "color": "#F59E0B",  # Amber / Orange
            "summary": "Some relevant overlap detected, but key technical competencies or terminology from the job description are missing.",
        }
    else:
        return {
            "tier": "Low Match",
            "badge": "<i class=\"fa-solid fa-circle-xmark\"></i> Low Alignment",
            "color": "#EF4444",  # Red
            "summary": "Significant differences between resume content and job requirements. Consider substantial customization.",
        }


def generate_recommendations(
    match_score: float,
    missing_skills: List[str],
    matching_skills: List[str],
    resume_word_count: int,
    job_word_count: int,
) -> List[Dict[str, str]]:
    """
    Generates personalized, structured recommendations for improving the resume.
    """
    recommendations = []

    # 1. Missing Skills Recommendation
    if missing_skills:
        top_missing = missing_skills[:6]
        skills_str = ", ".join(f"`{s}`" for s in top_missing)
        more_count = len(missing_skills) - len(top_missing)
        extra_note = f" (and {more_count} more)" if more_count > 0 else ""
        recommendations.append({
            "type": "Skill Gap",
            "icon": "<i class=\"fa-solid fa-bullseye\"></i>",
            "title": "Add Missing In-Demand Skills",
            "detail": f"The job description explicitly looks for {skills_str}{extra_note}. If you have experience with these tools or concepts, add them to your Skills section and project bullet points.",
        })
    else:
        recommendations.append({
            "type": "Skill Coverage",
            "icon": "<i class=\"fa-solid fa-star\"></i>",
            "title": "100% Technical Skill Coverage",
            "detail": "Outstanding! Your resume covers all key technical skills extracted from the job description.",
        })

    # 2. Alignment & ATS Keyword Strategy
    if match_score < 50.0:
        recommendations.append({
            "type": "Keyword Optimization",
            "icon": "<i class=\"fa-solid fa-pen-to-square\"></i>",
            "title": "Mirror Job Description Terminology",
            "detail": "Applicant Tracking Systems (ATS) scan for verbatim keywords. Review the job post and integrate relevant job title phrasing, methodologies, and framework names throughout your summary and experience.",
        })
    else:
        recommendations.append({
            "type": "Impact & Depth",
            "icon": "<i class=\"fa-solid fa-lightbulb\"></i>",
            "title": "Quantify Achievements with Matching Skills",
            "detail": f"You matched {len(matching_skills)} skills! Enhance these areas with concrete metrics (e.g., 'Engineered REST APIs with FastAPI resulting in 40% faster response times').",
        })

    # 3. Resume Length & Content Density
    if resume_word_count < 200:
        recommendations.append({
            "type": "Resume Length",
            "icon": "<i class=\"fa-solid fa-file-lines\"></i>",
            "title": "Expand Project & Experience Details",
            "detail": f"Your resume is relatively short (~{resume_word_count} words). Aim for 350–700 words by adding specific responsibilities, architectures, and outcomes.",
        })
    elif resume_word_count > 900:
        recommendations.append({
            "type": "Resume Length",
            "icon": "<i class=\"fa-solid fa-scissors\"></i>",
            "title": "Streamline & Focus Content",
            "detail": f"Your resume is quite extensive (~{resume_word_count} words). Trim legacy skills and keep bullets focused on relevance to this specific role.",
        })
    else:
        recommendations.append({
            "type": "Formatting",
            "icon": "<i class=\"fa-solid fa-wand-magic-sparkles\"></i>",
            "title": "Healthy Word Count & Density",
            "detail": f"Resume length (~{resume_word_count} words) is optimal for ATS parsing and human recruiter scanning.",
        })

    # 4. Action Verbs Best Practice
    recommendations.append({
        "type": "Action Verbs",
        "icon": "<i class=\"fa-solid fa-bolt\"></i>",
        "title": "Use Strong Action Verbs",
        "detail": "Begin each bullet point with strong impact verbs such as *Architected*, *Implemented*, *Engineered*, *Optimized*, or *Spearheaded* to stand out.",
    })

    return recommendations
