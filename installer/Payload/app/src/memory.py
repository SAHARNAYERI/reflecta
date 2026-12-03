"""
============================================================
Reflecta
Advanced Long Term Cognitive Memory Engine

Version: 3.0

Features:
- Vector Semantic Memory
- ChromaDB Persistent Storage
- Sentence Transformer Embeddings
- Duplicate Detection
- Importance Ranking
- Recent Memory API
- Semantic Recall
- Memory Statistics
- Profile Synchronization
- App Compatible API

============================================================
"""


from pathlib import Path
from datetime import datetime
import hashlib
import json



import chromadb
from sentence_transformers import SentenceTransformer





# ============================================================
# Configuration
# ============================================================


BASE_DIR = Path("data")


MEMORY_DB = BASE_DIR / "semantic_memory"


PROFILE_FILE = Path(
    "thinking_profile.json"
)


COLLECTION_NAME = (
    "mindmirror_cognitive_memory"
)


EMBEDDING_MODEL = (
    "all-MiniLM-L6-v2"
)





# ============================================================
# Embedding Model
# ============================================================


class EmbeddingEngine:


    def __init__(self):

        self.model = None



    def get_model(self):

        if self.model is None:

            self.model = SentenceTransformer(
                EMBEDDING_MODEL
            )


        return self.model



    def encode(self,text):

        return self.get_model().encode(

            text,

            normalize_embeddings=True

        ).tolist()







# ============================================================
# Profile System
# ============================================================


def default_profile():

    return {


        "profile_version":"3.0",


        "statistics":{


            "total_reflections":0,

            "total_messages":0

        },


        "thinking_patterns":{


            "frequency":{}

        },


        "emotional_profile":{


            "frequency":{}

        },


        "reflection_history":[]

    }





def load_profile():


    if not PROFILE_FILE.exists():

        return default_profile()



    try:

        with open(

            PROFILE_FILE,

            "r",

            encoding="utf-8"

        ) as f:

            data=json.load(f)



        base=default_profile()



        for key,value in base.items():

            if key not in data:

                data[key]=value



        return data



    except Exception:


        return default_profile()





def save_profile(profile):


    with open(

        PROFILE_FILE,

        "w",

        encoding="utf-8"

    ) as f:


        json.dump(

            profile,

            f,

            indent=2,

            ensure_ascii=False

        )






def update_profile(

        thought,

        response,

        chat_id=None

):


    profile=load_profile()



    profile["statistics"][

        "total_reflections"

    ] += 1



    pattern=response.get(

        "thinking_pattern",

        "unknown"

    )


    emotion=response.get(

        "emotional_signal",

        "unknown"

    )



    pf=profile[

        "thinking_patterns"

    ][

        "frequency"

    ]


    ef=profile[

        "emotional_profile"

    ][

        "frequency"

    ]



    pf[pattern]=pf.get(

        pattern,

        0

    )+1



    ef[emotion]=ef.get(

        emotion,

        0

    )+1



    profile["reflection_history"].append({


        "time":

        datetime.now().isoformat(),


        "thought":

        thought,


        "pattern":

        pattern,


        "emotion":

        emotion,

        "chat_id": chat_id

    })



    profile["reflection_history"] = profile[

        "reflection_history"

    ][-300:]



    save_profile(profile)



    return profile







# ============================================================
# Memory Engine
# ============================================================


class CognitiveMemory:



    def __init__(self):


        MEMORY_DB.mkdir(

            parents=True,

            exist_ok=True

        )



        self.client = chromadb.PersistentClient(

            path=str(MEMORY_DB)

        )



        self.collection = self.client.get_or_create_collection(

            COLLECTION_NAME

        )



        self.embedder=EmbeddingEngine()







    def create_id(self,text):


        return hashlib.sha256(

            text.encode()

        ).hexdigest()








    def create_memory_text(

            self,

            thought,

            response

    ):


        return f"""

USER THOUGHT:

{thought}

USER UNDERSTANDING:

{response.get("user_understanding", "")}

DIRECT ANSWER:

{response.get("direct_answer", "")}



PATTERN:

{response.get("thinking_pattern","")}



EMOTION:

{response.get("emotional_signal","")}



BIAS:

{response.get("cognitive_bias","")}



REFLECTION:

{response.get("reflection","")}



GROWTH:

{response.get("growth_observation","")}

POSSIBLE DRIVERS:

{response.get("possible_underlying_drivers", "")}

"""








    def importance(

            self,

            response

    ):


        score=0.5



        text=str(response).lower()



        important=[

            "goal",

            "future",

            "fear",

            "identity",

            "growth",

            "important"

        ]



        for item in important:


            if item in text:

                score +=0.05



        return min(score,1)








    def save_memory(

            self,

            thought,

            response,

            chat_id=None

    ):


        document=self.create_memory_text(

            thought,

            response

        )



        memory_id=self.create_id(document + (f"\nCHAT:{chat_id}" if chat_id else ""))



        existing=self.collection.get(

            ids=[memory_id]

        )



        if existing.get("ids"):

            return {

                "status":

                "duplicate"

            }



        embedding=self.embedder.encode(

            document

        )



        metadata={


            "importance":

            self.importance(response),


            "date":

            datetime.now().isoformat(),


            "pattern":

            str(response.get(

                "thinking_pattern",

                ""

            ))

        }

        if chat_id:
            metadata["chat_id"] = str(chat_id)




        self.collection.add(

            ids=[memory_id],

            documents=[document],

            embeddings=[embedding],

            metadatas=[metadata]

        )



        update_profile(

            thought,

            response,

            chat_id

        )



        return {


            "status":

            "saved",


            "id":

            memory_id

        }









    def search(

            self,

            thought,

            limit=5

    ):

        collection_size = self.collection.count()

        if collection_size == 0:

            return []

        limit = max(1, min(int(limit), collection_size))


        embedding=self.embedder.encode(

            thought

        )



        result=self.collection.query(

            query_embeddings=[embedding],

            n_results=limit

        )



        memories=[]



        docs=result.get(

            "documents",

            [[]]

        )[0]



        metas=result.get(

            "metadatas",

            [[]]

        )[0]



        for i,doc in enumerate(docs):


            memories.append({

                "memory":doc,

                "metadata":metas[i]

            })



        return memories







    def recent(self,limit=10):


        result=self.collection.get()



        docs=result.get(

            "documents",

            []

        )


        metas=result.get(

            "metadatas",

            []

        )


        output=[]


        for i,doc in enumerate(

            docs[-limit:]

        ):


            output.append({

                "memory":doc,

                "metadata":metas[-limit:][i]

            })


        return output








    def count(self):

        return self.collection.count()







# ============================================================
# Global Engine
# ============================================================


memory_engine=CognitiveMemory()







# ============================================================
# Public API For App
# ============================================================


def save_memory(

        thought,

        response,

        chat_id=None

):

    return memory_engine.save_memory(

        thought,

        response,

        chat_id

    )




def retrieve_semantic_memory(

        thought,

        limit=5

):

    return memory_engine.search(

        thought,

        limit

    )




def load_memory(

        limit=50

):

    return memory_engine.recent(

        limit

    )




def get_recent_memories(

        limit=10

):

    return memory_engine.recent(

        limit

    )


def get_learning_profile():

    profile = load_profile()

    def recurring(section):
        frequency = profile.get(section, {}).get("frequency", {})
        ranked = sorted(
            ((str(label), int(count)) for label, count in frequency.items() if label and int(count) > 1),
            key=lambda item: item[1],
            reverse=True,
        )
        return [{"label": label, "count": count} for label, count in ranked[:5]]

    return {
        "reflection_count": profile.get("statistics", {}).get("total_reflections", 0),
        "recurring_patterns": recurring("thinking_patterns"),
        "common_emotions": recurring("emotional_profile"),
    }




def get_memory_count():

    return memory_engine.count()





def clear_memory():

    global memory_engine


    memory_engine.client.delete_collection(

        COLLECTION_NAME

    )

    if PROFILE_FILE.exists():

        PROFILE_FILE.unlink()


    memory_engine=CognitiveMemory()



    return {

        "status":

        "cleared"

    }


def delete_chat_memories(chat_id):
    """Remove learned reflections linked to a deleted conversation."""
    result = memory_engine.collection.get(
        where={"chat_id": str(chat_id)},
        include=["metadatas"],
    )
    ids = result.get("ids", [])
    if ids:
        memory_engine.collection.delete(ids=ids)

    profile = load_profile()
    history = profile.get("reflection_history", [])
    removed = [entry for entry in history if entry.get("chat_id") == str(chat_id)]
    kept = [entry for entry in history if entry.get("chat_id") != str(chat_id)]
    profile["reflection_history"] = kept

    patterns = {}
    emotions = {}
    for entry in kept:
        pattern = entry.get("pattern", "unknown")
        emotion = entry.get("emotion", "unknown")
        patterns[pattern] = patterns.get(pattern, 0) + 1
        emotions[emotion] = emotions.get(emotion, 0) + 1
    profile.setdefault("thinking_patterns", {})["frequency"] = patterns
    profile.setdefault("emotional_profile", {})["frequency"] = emotions
    stats = profile.setdefault("statistics", {})
    stats["total_reflections"] = memory_engine.count()
    stats["total_messages"] = max(0, stats.get("total_messages", 0) - len(removed))
    save_profile(profile)
    return {"status": "deleted", "count": len(ids)}








# ============================================================
# Test
# ============================================================


if __name__=="__main__":


    print("="*60)

    print(
        "MindMirror Memory Engine Test"
    )

    print("="*60)



    test={


        "thinking_pattern":
        "comparison_thinking",


        "emotional_signal":
        "self doubt",


        "reflection":
        "User compares progress with others.",


        "growth_observation":
        "Focus on personal progress."

    }



    print(

        save_memory(

            "I feel behind AI engineers",

            test

        )

    )



    print(

        retrieve_semantic_memory(

            "AI engineer progress"

        )

    )


    print(

        "Memory count:",

        get_memory_count()

    )
