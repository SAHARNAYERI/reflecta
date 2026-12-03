from sentence_transformers import SentenceTransformer
import chromadb
from pathlib import Path


MODEL = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


DB_PATH = "memory/vector_db"


client = chromadb.PersistentClient(
    path=DB_PATH
)


collection = client.get_or_create_collection(
    name="mindmirror_memory"
)



def create_embedding(text):

    return MODEL.encode(
        text
    ).tolist()



def add_memory(memory_id, text):

    embedding = create_embedding(text)


    collection.add(

        ids=[str(memory_id)],

        documents=[text],

        embeddings=[embedding]

    )



def search_memory(query, limit=5):

    embedding = create_embedding(query)


    result = collection.query(

        query_embeddings=[embedding],

        n_results=limit

    )


    if result["documents"]:

        return result["documents"][0]


    return []
