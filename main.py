# Resume Analyzer v1 with PDF/DOCX support
import string
import os
import PyPDF2
import docx

# -----------------------------
# 1️⃣ Get resume file path from user
# -----------------------------
file_path = input("Enter resume file path (PDF or DOCX): ")

if not os.path.isfile(file_path):
    print("File not found. Please check the path.")
    exit()

# -----------------------------
# 2️⃣ Extract text from file
# -----------------------------
text = ""

if file_path.lower().endswith(".pdf"):
    with open(file_path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            text += page.extract_text() + " "
elif file_path.lower().endswith(".docx"):
    doc = docx.Document(file_path)
    for para in doc.paragraphs:
        text += para.text + " "
else:
    print("Unsupported file type. Only PDF or DOCX allowed.")
    exit()

# Preview extracted text (first 200 chars)
print("\n--- EXTRACTED RESUME TEXT (first 200 chars) ---")
print(text[:200])

# -----------------------------
# 3️⃣ Clean and prepare text
# -----------------------------
text = text.lower()
for char in string.punctuation:
    text = text.replace(char, "")
words = text.split()

# -----------------------------
# 4️⃣ Basic Analysis
# -----------------------------
print("\n--- BASIC ANALYSIS ---")
print("Total words:", len(words))

stopwords = ["and", "the", "is", "a", "an", "of", "in", "on", "for", "with"]
keywords = [word for word in words if len(word) > 6 and word not in stopwords]
print("Keywords:", list(set(keywords)))

# -----------------------------
# 5️⃣ Sentiment Analysis
# -----------------------------
positive_words = ["good", "great", "excellent", "happy", "success"]
negative_words = ["bad", "poor", "sad", "failure", "worst"]

sentiment_score = 0
for word in words:
    if word in positive_words:
        sentiment_score += 1
    elif word in negative_words:
        sentiment_score -= 1

print("\n--- SENTIMENT ---")
if sentiment_score > 0:
    print("Overall tone: Positive")
elif sentiment_score < 0:
    print("Overall tone: Negative")
else:
    print("Overall tone: Neutral")

# -----------------------------
# 6️⃣ Skill Detection
# -----------------------------
skills = ["python", "java", "c++", "sql", "ai", "machine learning", "leadership", "communication"]

detected_skills = [skill for skill in skills if skill in text]

print("\n--- SKILL ANALYSIS ---")
if detected_skills:
    print("Detected Skills:", detected_skills)
else:
    print("No skills detected")

# -----------------------------
# 7️⃣ Resume Score (Weighted)
# -----------------------------
score = 0
core_skills = ["python", "ai", "sql", "machine learning"]
soft_skills = ["communication", "leadership"]

for skill in detected_skills:
    if skill in core_skills:
        score += 25
    elif skill in soft_skills:
        score += 10

if score > 100:
    score = 100

print("\n--- RESUME SCORE ---")
print("Resume Score:", score, "/ 100")

# -----------------------------
# 8️⃣ Suggestions for Missing Skills
# -----------------------------
required_skills = ["python", "ai", "sql", "machine learning", "communication"]
skill_suggestions = {
    "python": "Keep practicing Python projects",
    "sql": "Consider learning SQL basics via tutorials",
    "ai": "Try AI mini-projects to strengthen skills",
    "machine learning": "Try a beginner ML course on Python",
    "communication": "Join online communication workshops"
}

missing_skills = [skill for skill in required_skills if skill not in detected_skills]

print("\n--- SUGGESTIONS ---")
if missing_skills:
    print("Consider improving these skills:")
    for skill in missing_skills:
        print("-", skill_suggestions[skill])
else:
    print("Great! Your skill set is strong.")
