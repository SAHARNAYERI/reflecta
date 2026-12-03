"""
====================================================
Reflecta
Advanced Cognitive Context Engine

Version:
Production Architecture

Responsibilities:

- Merge all cognitive layers
- Connect semantic memory
- Build LLM context
- Track user evolution
- Provide identity understanding

====================================================
"""


from pathlib import Path
from datetime import datetime
import json



# ====================================================
# Paths
# ====================================================


BASE_DIR = Path(".")


FILES = {


    "profile":
    BASE_DIR / "thinking_profile.json",


    "model":
    BASE_DIR / "cognitive_model.json",


    "insights":
    BASE_DIR / "insights.json",


    "evolution":
    BASE_DIR / "evolution.json",


    "context":
    BASE_DIR / "cognitive_context.json"

}






# ====================================================
# Safe JSON
# ====================================================


def load_json(path):


    if not path.exists():

        return {}



    try:

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as f:

            return json.load(f)



    except Exception:

        return {}






def save_json(path,data):


    with open(
        path,
        "w",
        encoding="utf-8"
    ) as f:


        json.dump(
            data,
            f,
            indent=2,
            ensure_ascii=False
        )







# ====================================================
# Profile Analysis
# ====================================================


def get_profile():


    return load_json(
        FILES["profile"]
    )







def extract_patterns(profile):


    patterns = profile.get(
        "patterns",
        {}
    )


    result=[]



    for name,count in sorted(
        patterns.items(),
        key=lambda x:x[1],
        reverse=True
    ):


        result.append({

            "pattern":name,

            "frequency":count

        })



    return result[:10]








# ====================================================
# Memory Integration
# ====================================================


def get_semantic_memories():


    try:


        from src.memory import (
            retrieve_semantic_memory
        )



        memories = retrieve_semantic_memory(
            "user thinking patterns goals fears",
            limit=5
        )



        clean=[]


        for item in memories:


            clean.append({

                "content":
                item.get(
                    "memory",
                    ""
                ),


                "metadata":
                item.get(
                    "metadata",
                    {}

                )

            })


        return clean



    except Exception:


        return []









# ====================================================
# Cognitive Identity
# ====================================================


def build_identity():



    profile=get_profile()



    patterns=extract_patterns(
        profile
    )



    if not patterns:


        return (
            "User identity is still developing."
        )



    dominant=", ".join(

        [
            x["pattern"]

            for x in patterns[:3]
        ]

    )



    return (

        "User usually demonstrates: "

        + dominant

    )









# ====================================================
# Strength Detection
# ====================================================


def detect_strengths():


    return [


        "Goal oriented thinking",


        "Desire for improvement",


        "Self reflection ability",


        "Interest in learning"


    ]









# ====================================================
# Challenge Detection
# ====================================================


def detect_challenges():


    profile=get_profile()



    patterns=extract_patterns(
        profile
    )


    challenges=[]



    for item in patterns:


        p=item["pattern"]



        if "comparison" in p:


            challenges.append(

                "Comparing progress with others"

            )


        if "perfection" in p:


            challenges.append(

                "Very high standards"

            )


        if "doubt" in p:


            challenges.append(

                "Self confidence issues"

            )



    return challenges











# ====================================================
# Evolution
# ====================================================


def get_evolution():


    data=load_json(

        FILES["evolution"]

    )


    return data.get(

        "history",

        []

    )









# ====================================================
# Main Context Builder
# ====================================================


def build_context():



    context={


        "timestamp":

        datetime.now().isoformat(
            timespec="seconds"
        ),



        "identity":

        build_identity(),



        "dominant_patterns":

        extract_patterns(
            get_profile()
        ),



        "strengths":

        detect_strengths(),



        "challenges":

        detect_challenges(),



        "semantic_memory":

        get_semantic_memories(),



        "evolution":

        get_evolution()

    }



    save_json(

        FILES["context"],

        context

    )



    return context











# ====================================================
# LLM Prompt Builder
# ====================================================


def context_to_prompt(context):



    return f"""

You are analyzing a user with long term memory.


USER IDENTITY:

{context["identity"]}



DOMINANT PATTERNS:

{context["dominant_patterns"]}



STRENGTHS:

{context["strengths"]}



CHALLENGES:

{context["challenges"]}



PREVIOUS SEMANTIC MEMORIES:

{context["semantic_memory"]}



EVOLUTION:

{context["evolution"]}



Use this context silently.

Do not mention memory.

Do not reveal internal profile.

Use it to create deeper reflection.

"""







# ====================================================
# Public API
# ====================================================


def get_cognitive_context():


    return build_context()





def get_llm_context():


    context=get_cognitive_context()


    return context_to_prompt(
        context
    )








# ====================================================
# Test
# ====================================================


if __name__=="__main__":


    data=get_cognitive_context()


    print(
        json.dumps(
            data,
            indent=2,
            ensure_ascii=False
        )
    )
