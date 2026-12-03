"""
====================================================
Reflecta
Production Semantic Memory Engine

Features:
- Vector memory
- Semantic retrieval
- Importance ranking
- Duplicate protection
- Cognitive metadata
- Long term memory
- Local embeddings
====================================================
"""


from pathlib import Path
from datetime import datetime
import hashlib
import chromadb

from sentence_transformers import SentenceTransformer



# =====================================================
# Config
# =====================================================


MODEL_NAME = "all-MiniLM-L6-v2"


DATABASE_PATH = Path(
    "data/semantic_memory"
)


COLLECTION_NAME = (
    "mindmirror_long_term_memory"
)


DEFAULT_RESULTS = 5





# =====================================================
# Embedding Engine
# =====================================================


class EmbeddingEngine:


    def __init__(self):

        self.model = None



    def get_model(self):

        if self.model is None:

            self.model = SentenceTransformer(
                MODEL_NAME
            )

        return self.model



    def encode(self,text):

        model=self.get_model()

        vector=model.encode(
            text,
            normalize_embeddings=True
        )

        return vector.tolist()







# =====================================================
# Semantic Memory
# =====================================================


class SemanticMemory:



    def __init__(self):


        DATABASE_PATH.mkdir(
            parents=True,
            exist_ok=True
        )


        self.client = chromadb.PersistentClient(
            path=str(DATABASE_PATH)
        )


        self.collection = (
            self.client
            .get_or_create_collection(
                COLLECTION_NAME
            )
        )


        self.embedder = EmbeddingEngine()





    # -----------------------------------------------
    # ID
    # -----------------------------------------------


    def make_id(self,text):

        return hashlib.sha256(
            text.encode("utf-8")
        ).hexdigest()






    # -----------------------------------------------
    # Build Memory
    # -----------------------------------------------


    def create_memory_text(
            self,
            thought,
            analysis
    ):


        return f"""

USER THOUGHT:

{thought}


REFLECTION:

{analysis.get(
"reflection",
""
)}


PATTERN:

{analysis.get(
"thinking_pattern",
""
)}


EMOTION:

{analysis.get(
"emotional_signal",
""
)}


BIAS:

{analysis.get(
"cognitive_bias",
""
)}


QUESTION:

{analysis.get(
"deep_question",
""
)}


GROWTH:

{analysis.get(
"growth_observation",
""
)}

"""





    # -----------------------------------------------
    # Importance
    # -----------------------------------------------


    def importance_score(
            self,
            analysis
    ):


        score=0.5


        fields=str(
            analysis
        ).lower()



        keywords=[

            "fear",
            "future",
            "comparison",
            "identity",
            "goal",
            "growth",
            "self",
            "emotion"

        ]


        for word in keywords:

            if word in fields:

                score +=0.05



        return min(
            round(score,2),
            1.0
        )







    # -----------------------------------------------
    # Save
    # -----------------------------------------------


    def save(
            self,
            thought,
            analysis
    ):


        text=self.create_memory_text(
            thought,
            analysis
        )


        memory_id=self.make_id(
            text
        )



        try:

            existing=self.collection.get(
                ids=[memory_id]
            )


            if existing["ids"]:

                return {
                    "status":
                    "duplicate"
                }


        except:

            pass





        embedding=self.embedder.encode(
            text
        )



        metadata={


            "created":

            datetime.now()
            .isoformat(),



            "importance":

            str(
                self.importance_score(
                    analysis
                )
            ),



            "pattern":

            analysis.get(
                "thinking_pattern",
                ""
            )


        }




        self.collection.add(

            ids=[memory_id],

            embeddings=[embedding],

            documents=[text],

            metadatas=[metadata]

        )



        return {


            "status":
            "saved",


            "id":
            memory_id

        }








    # -----------------------------------------------
    # Recall
    # -----------------------------------------------


    def recall(
            self,
            thought,
            limit=DEFAULT_RESULTS
    ):


        embedding=self.embedder.encode(
            thought
        )


        try:

            result=self.collection.query(

                query_embeddings=[
                    embedding
                ],

                n_results=limit*2

            )


        except Exception:

            return []




        memories=[]



        docs=result.get(
            "documents",
            [[]]
        )[0]


        metas=result.get(
            "metadatas",
            [[]]
        )[0]



        for doc,meta in zip(
            docs,
            metas
        ):


            memories.append({

                "memory":doc,

                "metadata":meta

            })




        return memories[:limit]






# =====================================================
# Global Engine
# =====================================================


memory_engine=SemanticMemory()





# =====================================================
# Public API
# =====================================================


def save_semantic_memory(
        thought,
        response
):

    return memory_engine.save(
        thought,
        response
    )





def retrieve_semantic_memory(
        thought,
        limit=5
):

    return memory_engine.recall(
        thought,
        limit
    )






if __name__=="__main__":


    print(
        retrieve_semantic_memory(
            "I feel behind AI engineers"
        )
    )