import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Load dataset
df = pd.read_csv("data/jobs.csv")

# Combine skills + description
df["text"] = df["skills"] + " " + df["description"]

# Convert text to vectors
vectorizer = TfidfVectorizer()
job_vectors = vectorizer.fit_transform(df["text"])

def recommend_jobs(user_skills, top_n=3):
    user_vector = vectorizer.transform([user_skills])
    similarity = cosine_similarity(user_vector, job_vectors)
    scores = similarity[0]
    
    df["score"] = scores
    recommended = df.sort_values(by="score", ascending=False).head(top_n)
    
    return recommended[["title", "skills", "score"]]

# Test
if __name__ == "__main__":
    user_input = "python machine learning sql"
    print(recommend_jobs(user_input))