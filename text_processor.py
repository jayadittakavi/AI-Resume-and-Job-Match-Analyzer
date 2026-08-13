"""
Text Processor Module
Provides NLP preprocessing functions to clean and normalize resume and job description text.
Designed to be simple, readable, and beginner-friendly.
"""

import re
import string
from typing import Dict, Any


def clean_text(text: str) -> str:
    """
    Cleans and normalizes text for NLP processing.

    Steps performed:
    1. Converts text to lowercase.
    2. Removes URLs and web links.
    3. Removes email addresses.
    4. Replaces special characters, bullets, and punctuation with spaces.
    5. Normalizes multiple spaces and newlines into single spaces.
    6. Strips leading and trailing whitespaces.

    Parameters:
        text (str): Raw input text.

    Returns:
        str: Cleaned and normalized text.
    """
    if not text or not isinstance(text, str):
        return ""

    # Step 1: Lowercase text
    cleaned = text.lower()

    # Step 2: Remove URLs (http, https, www)
    cleaned = re.sub(r"https?://\S+|www\.\S+", " ", cleaned)

    # Step 3: Remove email addresses
    cleaned = re.sub(r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b", " ", cleaned)

    # Step 4: Remove phone numbers (optional standard formats)
    cleaned = re.sub(r"\b(?:\+?\d{1,3}[-.\s]?)?\(?\d{3}\)?[-.\s]?\d{3}[-.\s]?\d{4}\b", " ", cleaned)

    # Step 5: Replace special bullet characters, emojis, and unwanted symbols
    # Keep alphanumeric characters and common programming connectors like +, #, /, -
    cleaned = re.sub(r"[^\w\s\+\#\/\-]", " ", cleaned)

    # Step 6: Normalize hyphens and slashes surrounded by spaces
    cleaned = re.sub(r"\s+[\-\/]\s+", " ", cleaned)

    # Step 7: Collapse multiple whitespace characters (tabs, newlines, spaces) into a single space
    cleaned = re.sub(r"\s+", " ", cleaned)

    return cleaned.strip()


def get_text_statistics(text: str) -> Dict[str, Any]:
    """
    Computes basic text statistics for reporting and analysis.

    Parameters:
        text (str): Input text (raw or cleaned).

    Returns:
        dict: Word count, character count, line count, and average word length.
    """
    if not text:
        return {
            "word_count": 0,
            "char_count": 0,
            "line_count": 0,
            "avg_word_length": 0.0,
        }

    words = text.split()
    word_count = len(words)
    char_count = len(text)
    line_count = len(text.splitlines())
    avg_word_length = round(sum(len(w) for w in words) / word_count, 1) if word_count > 0 else 0.0

    return {
        "word_count": word_count,
        "char_count": char_count,
        "line_count": line_count,
        "avg_word_length": avg_word_length,
    }
