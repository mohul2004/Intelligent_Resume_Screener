from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Loading the model
model = SentenceTransformer("all-MiniLM-L6-v2")

def compute_similarity(resume_text, job_description):
    # Generate embeddings
    resume_embedding = model.encode(resume_text)
    jd_embedding = model.encode(job_description)

    # Reshape for cosine similarity
    resume_embedding = resume_embedding.reshape(1, -1)
    jd_embedding = jd_embedding.reshape(1, -1)

    # Compute similarity
    similarity_score = cosine_similarity(resume_embedding, jd_embedding)[0][0]

    return similarity_score