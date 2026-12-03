"""
Reflecta
Vector Memory Storage
"""

import chromadb
from pathlib import Path



DB_PATH = Path(
    "data/vector_memory"
)



client = chromadb.PersistentClient(
    path=str(DB_PATH)
)



collection = client.get_or_create_collection(
    name="mindmirror_memory"
)





def add_memory(
        memory_id,
        text,
        embedding,
        metadata
):


    collection.add(

        ids=[
            memory_id
        ],

        documents=[
            text
        ],

        embeddings=[
            embedding
        ],

        metadatas=[
            metadata
        ]

    )





def search_memory(
        embedding,
        limit=5
):


    result = collection.query(

        query_embeddings=[
            embedding
        ],

        n_results=limit

    )


    memories = []


    if result["documents"]:


        for i, doc in enumerate(
            result["documents"][0]
        ):

            memories.append({

                "text":
                doc,


                "metadata":
                result["metadatas"][0][i]

            })


    return memories
