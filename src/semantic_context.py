"""
Reflecta
Semantic Cognitive Context Engine

Combines:

- Semantic Memory Retrieval
- Cognitive Identity
- Thinking Patterns
- Previous Reflections
- Similar Past Experiences

Creates a continuous personal context layer.
"""


import json
from pathlib import Path
from datetime import datetime



from src.semantic_memory import (
    retrieve_semantic_memory
)


from src.cognitive_context import (
    get_cognitive_context
)





MEMORY_FILE = Path("memory.json")

CONTEXT_FILE = Path(
    "semantic_context.json"
)





# ==================================================
# Memory Loader
# ==================================================

def load_memories():


    if not MEMORY_FILE.exists():

        return []



    try:

        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as file:


            data = json.load(file)


            if isinstance(
                data,
                list
            ):

                return data



    except Exception:

        pass



    return []







# ==================================================
# Extract Personal History
# ==================================================

def extract_personal_history(
        memories
):


    history = []


    for item in memories[-15:]:


        history.append(

            {

                "thought":
                    item.get(
                        "thought",
                        ""
                    ),


                "pattern":
                    item.get(
                        "thinking_pattern",
                        ""
                    ),


                "reflection":
                    item.get(
                        "reflection",
                        ""
                    )[:200]

            }

        )


    return history







# ==================================================
# Semantic Retrieval
# ==================================================

def search_related_memories(
        thought,
        limit=5
):


    try:


        results = retrieve_semantic_memory(

            thought,

            limit

        )


        formatted = []



        for item in results:


            formatted.append(

                {

                    "memory":
                    item.get(
                        "memory",
                        ""
                    ),


                    "metadata":
                    item.get(
                        "metadata",
                        {}

                    )

                }

            )



        return formatted



    except Exception:


        return []








# ==================================================
# Cognitive Context Builder
# ==================================================

def build_semantic_context(
        thought
):


    cognitive = get_cognitive_context()


    memories = load_memories()



    context = {


        "generated_at":

        datetime.now().isoformat(
            timespec="seconds"
        ),



        "current_thought":

        thought,



        "cognitive_identity":

        cognitive.get(
            "identity",
            ""
        ),



        "dominant_patterns":

        cognitive.get(
            "dominant_patterns",
            []
        ),



        "thinking_traits":

        cognitive.get(
            "thinking_traits",
            []
        ),



        "strengths":

        cognitive.get(
            "strengths",
            []
        ),



        "challenges":

        cognitive.get(
            "challenges",
            []
        ),



        "previous_reflections":

        extract_personal_history(
            memories
        ),



        "related_semantic_memories":

        search_related_memories(
            thought
        ),



        "engine":

        "Reflecta Semantic Context Engine"

    }



    return context







# ==================================================
# Save
# ==================================================

def save_semantic_context(
        context
):


    with open(

        CONTEXT_FILE,

        "w",

        encoding="utf-8"

    ) as file:


        json.dump(

            context,

            file,

            indent=2,

            ensure_ascii=False

        )






# ==================================================
# Public API
# ==================================================

def get_semantic_context(
        thought
):


    context = build_semantic_context(
        thought
    )


    save_semantic_context(
        context
    )


    return context







# ==================================================
# Test
# ==================================================

def main():


    print()

    print(
        "="*60
    )

    print(
        "       Reflecta Semantic Context"
    )

    print(
        "="*60
    )



    thought = input(
        "\nEnter thought: "
    )



    result = get_semantic_context(
        thought
    )



    print()



    print(

        json.dumps(

            result,

            indent=2,

            ensure_ascii=False

        )

    )







if __name__ == "__main__":

    main()