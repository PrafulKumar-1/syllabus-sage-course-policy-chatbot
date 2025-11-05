import nltk
import random
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Download required NLTK data (only needs to be done once)
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt')
try:
    nltk.data.find('corpora/wordnet')
except LookupError:
    nltk.download('wordnet')
try:
    nltk.data.find('corpora/stopwords')
except LookupError:
    nltk.download('stopwords')

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer
import re

# Sample syllabus data (replace with actual data)
syllabus_data = {
    "CS101": {
        "description": "Introduction to Computer Science. This course covers fundamental programming concepts.",
        "grading": "40% Homework, 30% Midterm, 30% Final Exam",
        "late_policy": "Late submissions will be penalized 10% per day.",
        "academic_integrity": "All work must be your own. Plagiarism will not be tolerated."
    },
    "MATH201": {
        "description": "Calculus I. Limits, derivatives, and integrals.",
        "grading": "25% Quizzes, 35% Midterm, 40% Final Exam",
        "late_policy": "No late submissions accepted.",
        "academic_integrity": "Collaboration is encouraged, but individual submissions are required."
    },
    "ENG101": {
        "description": "Freshman Composition. Focus on writing and rhetoric.",
        "grading": "30% Essays, 30% Research Paper, 40% Participation",
        "late_policy": "Late essays will be penalized one letter grade per day.",
        "academic_integrity": "Proper citation is required. Plagiarism will result in a failing grade."
    }
}

# Preprocessing functions
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

def preprocess_text(text):
    text = re.sub(r'[^\w\s]', '', text, re.UNICODE)
    text = text.lower()
    text = [lemmatizer.lemmatize(token) for token in text.split(" ")]
    text = [lemmatizer.lemmatize(token, "v") for token in text]
    text = [word for word in text if not word in stop_words]
    text = " ".join(text)
    return text

# Create a corpus of syllabus information
corpus = []
course_names = []
for course, info in syllabus_data.items():
    course_names.append(course)
    combined_info = " ".join(info.values())
    corpus.append(preprocess_text(combined_info))

# Vectorize the corpus
vectorizer = TfidfVectorizer()
vectorizer.fit(corpus)

def chatbot_response(user_input):
    user_input = preprocess_text(user_input)
    user_vector = vectorizer.transform([user_input])

    similarity_scores = cosine_similarity(user_vector, vectorizer.transform(corpus))
    best_match_index = similarity_scores.argmax()
    best_match_course = course_names[best_match_index]

    # Find the most relevant section within the syllabus
    course_info = syllabus_data[best_match_course]
    section_scores = {}
    for section, text in course_info.items():
        section_vector = vectorizer.transform([preprocess_text(text)])
        section_scores[section] = cosine_similarity(user_vector, section_vector)[0][0]

    best_section = max(section_scores, key=section_scores.get)

    if similarity_scores[0, best_match_index] < 0.2:
        return "I'm sorry, I don't have information about that."
    else:
        return syllabus_data[best_match_course][best_section]

# Example usage (no user input)
questions = [
    "What is the grading breakdown for CS101?",
    "What is the late policy for MATH201?",
    "Tell me about academic integrity in ENG101",
    "What topics are covered in Calculus I?"
]

for question in questions:
    response = chatbot_response(question)
    print(f"Question: {question}")
    print(f"Answer: {response}\n")