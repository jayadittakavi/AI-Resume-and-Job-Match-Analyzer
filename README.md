# 🤖 AI Resume & Job Match Analyzer

An NLP-powered web application that analyzes a candidate's resume against a target job description and provides an explainable job-match score, skill-gap analysis, and actionable resume recommendations.

The application combines **NLP preprocessing, TF-IDF vectorization, cosine similarity, and technical skill matching** to help job seekers understand how well their resume aligns with a target role.

---

## 🚀 Project Overview

Job seekers often apply for multiple roles without knowing how closely their resume matches the requirements of a specific job.

This project solves that problem by allowing users to:

- Upload a resume in PDF format
- Enter or paste a target job description
- Extract and preprocess resume text
- Identify technical skills
- Compare resume skills with job requirements
- Calculate text similarity using TF-IDF and cosine similarity
- Calculate technical skill coverage
- Identify matching, missing, and additional skills
- Generate actionable resume improvement recommendations

The goal is to provide a simple and explainable resume-job matching system rather than a black-box prediction.

---

## ✨ Key Features

### 📄 Resume Analysis
- PDF resume upload
- Automatic text extraction
- Page and word count information
- Text preprocessing

### 🧠 NLP & Machine Learning
- Text normalization
- Regex-based text cleaning
- TF-IDF vectorization
- Cosine similarity
- Configurable TF-IDF n-gram range
- Optional English stop-word removal

### 🔎 Skill Analysis
- Predefined technical skill catalog
- Custom skill support
- Matching skills detection
- Missing skills detection
- Additional skills detection
- Skill coverage calculation

### 📊 Match Analysis
- Overall resume-job match score
- TF-IDF similarity score
- Skill match score
- Match grade
- Skill breakdown
- Top overlapping keywords

### 💡 Resume Recommendations
The application generates recommendations based on:
- Missing skills
- Resume content
- Match score
- Resume word count
- Keyword alignment

### 🖥️ Interactive Dashboard
Built using Streamlit with:
- Resume upload
- Job description input
- Analysis dashboard
- Skill analysis
- TF-IDF analysis
- Text inspection
- NLP configuration options

---

## 🏗️ System Architecture

```text
                    ┌─────────────────────┐
                    │        User         │
                    └──────────┬──────────┘
                               │
                    ┌──────────▼──────────┐
                    │    Streamlit UI     │
                    └──────────┬──────────┘
                               │
              ┌────────────────┴────────────────┐
              │                                 │
      ┌───────▼────────┐              ┌────────▼─────────┐
      │  Resume PDF    │              │ Job Description  │
      └───────┬────────┘              └────────┬─────────┘
              │                                │
      ┌───────▼────────┐              ┌────────▼─────────┐
      │     PyPDF      │              │   Text Input     │
      │ Text Extraction│              │                  │
      └───────┬────────┘              └────────┬─────────┘
              │                                │
              └────────────────┬───────────────┘
                               │
                    ┌──────────▼──────────┐
                    │ NLP Preprocessing   │
                    │ Regex / Cleaning    │
                    └──────────┬──────────┘
                               │
                 ┌─────────────┴─────────────┐
                 │                           │
        ┌────────▼────────┐        ┌─────────▼────────┐
        │ Skill Extraction│        │    TF-IDF        │
        │ & Skill Matching│        │   Vectorization  │
        └────────┬────────┘        └─────────┬────────┘
                 │                           │
                 │                  ┌────────▼────────┐
                 │                  │ Cosine Similarity│
                 │                  └────────┬────────┘
                 │                           │
                 └────────────┬──────────────┘
                              │
                    ┌─────────▼──────────┐
                    │ Composite Match    │
                    │       Score        │
                    └─────────┬──────────┘
                              │
                    ┌─────────▼──────────┐
                    │ Recommendations &  │
                    │    Skill Gaps      │
                    └─────────┬──────────┘
                              │
                    ┌─────────▼──────────┐
                    │   Result Dashboard │
                    └────────────────────┘
```

---

## 📊 Match Score

The application combines two signals to calculate the overall match score:

- **TF-IDF Cosine Similarity — 35%**
- **Technical Skill Match — 65%**

### Formula

```text
Overall Match Score =
(TF-IDF Similarity × 0.35)
+
(Skill Match Ratio × 0.65)
```

This approach gives greater importance to explicit technical skill coverage while still considering textual similarity between the resume and job description.

---

## 🔤 NLP Configuration

The application provides configurable NLP options.

### TF-IDF N-grams

Users can select the n-gram range used by the TF-IDF vectorizer.

For example:

```text
(1, 2)
```

represents:

- Unigrams → individual words
- Bigrams → two-word phrases

Example:

```text
Machine
Learning
Machine Learning
```

This helps capture both individual technical terms and common technical phrases.

### Stop Words

The application can optionally remove common English stop words such as:

```text
the
is
a
an
and
of
to
```

This helps focus the TF-IDF representation on more informative terms.

---

## 🧩 Skill Matching

The application contains a predefined technical skill catalog and also supports custom skills.

Example:

```text
Python
SQL
Pandas
NumPy
Scikit-learn
TensorFlow
PyTorch
OpenCV
Docker
Git
AWS
```

Users can also provide additional skills such as:

```text
LangChain, Snowflake, PySpark
```

The system categorizes skills into:

### Matching Skills

Skills present in both the resume and job description.

### Missing Skills

Skills required by the job description but not detected in the resume.

### Additional Skills

Skills present in the resume but not specifically detected in the job description.

---

## 🛠️ Tech Stack

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Frontend / UI | Streamlit |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF, Regex, Text Preprocessing |
| Similarity | Cosine Similarity |
| PDF Processing | PyPDF |
| Data Processing | Pandas, NumPy |
| Testing | Python |
| Version Control | Git, GitHub |

---

## 📁 Project Structure

```text
ai-resume-job-match-analyzer/
│
├── app.py
├── README.md
├── requirements.txt
├── test_pipeline.py
├── LICENSE
├── .gitignore
│
├── src/
│   ├── __init__.py
│   ├── matcher.py
│   ├── pdf_parser.py
│   ├── skills.py
│   └── text_processor.py
│
├── data/
│   ├── sample_job_description.txt
│   ├── sample_resume.txt
│   ├── sample_resume.pdf
│   └── create_sample_pdf.py
│
└── screenshots/
    ├── dashboard.png
    ├── skill-analysis.png
    └── tfidf-analysis.png
```

---

## ⚙️ Installation

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/ai-resume-job-match-analyzer.git
```

### 2. Navigate to the project

```bash
cd ai-resume-job-match-analyzer
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

#### Windows PowerShell

```powershell
.\venv\Scripts\Activate.ps1
```

#### Windows CMD

```cmd
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶️ Run the Application

Start the Streamlit application:

```bash
streamlit run app.py
```

Then open:

```text
http://localhost:8501
```

---

## 🧪 Test the ML/NLP Pipeline

The project also includes a pipeline test:

```bash
python test_pipeline.py
```

This validates the main processing flow including:

```text
PDF/Text Input
      ↓
Text Preprocessing
      ↓
Skill Extraction
      ↓
TF-IDF
      ↓
Cosine Similarity
      ↓
Skill Matching
      ↓
Match Score
      ↓
Recommendations
```

---

## 📸 Application Preview

### Main Dashboard

![Dashboard](screenshots/dashboard.png)

### Skill Gap Analysis

![Skill Analysis](screenshots/skill-analysis.png)

### TF-IDF Analysis

![TF-IDF Analysis](screenshots/tfidf-analysis.png)

---

## 🎯 Example Use Case

A candidate applying for a Machine Learning Engineer role can upload their resume and paste the job description.

The application can identify:

```text
Overall Match Score
        ↓
TF-IDF Similarity
        ↓
Skill Match
        ↓
Matching Skills
        ↓
Missing Skills
        ↓
Additional Skills
        ↓
Resume Recommendations
```

This helps the candidate understand where their resume aligns with the target role and where skill or keyword gaps exist.

---

## 🔬 Technical Highlights

This project demonstrates practical implementation of:

- Python application development
- Natural Language Processing
- Machine Learning
- Text vectorization
- Similarity measurement
- Feature engineering
- Rule-based skill extraction
- Data processing
- Interactive dashboard development
- Modular Python project structure
- Basic pipeline testing

---

## ⚠️ Limitations

- Skill extraction depends on the predefined skill catalog and user-added custom skills.
- TF-IDF is based on statistical word/phrase representation and does not provide deep semantic understanding.
- The system does not currently estimate years of experience for individual skills.
- Complex scanned/image-based PDFs may require OCR for reliable text extraction.
- Synonyms and contextual relationships may not always be detected.

---

## 🔮 Future Improvements

Potential improvements include:

- Semantic embeddings using Sentence Transformers
- LLM-assisted resume recommendations
- Experience and duration extraction
- OCR support for scanned resumes
- Automatic resume tailoring
- Resume version comparison
- Cloud deployment
- Job recommendation based on resume profile

---

## 👩‍💻 Author

**Jaya Dittakavi**

MCA Graduate | Python | Machine Learning | NLP | Data Analytics

---

## ⭐ If You Find This Project Useful

Consider giving the repository a ⭐ on GitHub.
