"""
Reflecta
Cognitive Context Engine

Creates a complete mental context layer
between memory systems and LLM.

Combines:

- Cognitive Model
- Thinking Profile
- Insights
- Evolution
- Semantic Memories

Purpose:

Before generating a reflection,
Reflecta can help explore:

"Who is this user?"
"How does this user usually think?"
"What patterns repeat?"
"What previous experiences are relevant?"

"""


import json
from pathlib import Path
from datetime import datetime



# ==================================================
# Files
# ==================================================


COGNITIVE_MODEL_FILE = Path(
    "cognitive_model.json"
)


PROFILE_FILE = Path(
    "thinking_profile.json"
)


INSIGHTS_FILE = Path(
    "insights.json"
)


EVOLUTION_FILE = Path(
    "evolution.json"
)



CONTEXT_FILE = Path(
    "cognitive_context.json"
)




# ==================================================
# Safe JSON loader
# ==================================================


def load_json(path):


    if not path.exists():

        return {}



    try:

        with open(
            path,
            "r",
            encoding="utf-8"
        ) as file:


            return json.load(file)



    except Exception:


        return {}






# ==================================================
# Cognitive identity
# ==================================================


def extract_identity(model):


    return model.get(

        "cognitive_identity",

        "No cognitive identity detected yet."

    )







# ==================================================
# Dominant patterns
# ==================================================


def extract_patterns(model):


    patterns = []


    for item in model.get(
        "dominant_patterns",
        []
    ):


        patterns.append(

            {

                "pattern":
                item.get(
                    "pattern",
                    ""
                ),


                "frequency":
                item.get(
                    "frequency",
                    0
                )

            }

        )


    return patterns







# ==================================================
# Personality traits
# ==================================================


def extract_traits(model):


    return model.get(

        "thinking_traits",

        []

    )







# ==================================================
# Strengths
# ==================================================


def extract_strengths(model):


    return model.get(

        "strengths",

        []

    )






# ==================================================
# Challenges
# ==================================================


def extract_challenges(model):


    return model.get(

        "challenges",

        []

    )







# ==================================================
# Evolution analysis
# ==================================================


def extract_evolution():


    data = load_json(
        EVOLUTION_FILE
    )


    return data.get(

        "detected_evolution",

        []

    )








# ==================================================
# Insights
# ==================================================


def extract_insights():


    data = load_json(

        INSIGHTS_FILE

    )


    return {


        "thinking_style":

        data.get(

            "thinking_style",

            []

        ),



        "summary":

        data.get(

            "cognitive_summary",

            ""

        )

    }







# ==================================================
# Semantic memory formatting
# ==================================================


def get_semantic_context():


    """
    Placeholder.

    Later connected directly
    to ChromaDB retrieval.

    """



    return [

        "Semantic memory retrieval will be connected."

    ]






# ==================================================
# Build full context
# ==================================================


def build_cognitive_context():



    model = load_json(

        COGNITIVE_MODEL_FILE

    )



    insights = extract_insights()



    context = {



        "generated_at":

        datetime.now().isoformat(

            timespec="seconds"

        ),




        "identity":

        extract_identity(

            model

        ),




        "dominant_patterns":

        extract_patterns(

            model

        ),




        "thinking_traits":

        extract_traits(

            model

        ),




        "strengths":

        extract_strengths(

            model

        ),




        "challenges":

        extract_challenges(

            model

        ),




        "evolution":

        extract_evolution(),




        "insights":

        insights,




        "semantic_memory":

        get_semantic_context()

    }



    return context







# ==================================================
# Convert context to LLM prompt
# ==================================================


def context_to_prompt(context):


    prompt = f"""

USER COGNITIVE PROFILE

==============================


Identity:

{context["identity"]}



Dominant Thinking Patterns:

{context["dominant_patterns"]}



Thinking Traits:

{context["thinking_traits"]}



Strengths:

{context["strengths"]}



Challenges:

{context["challenges"]}



Evolution History:

{context["evolution"]}



Previous Insights:

{context["insights"]}



Relevant Semantic Memories:

{context["semantic_memory"]}



==============================


Use this information only
to understand the user's
thinking patterns.

Do not mention this profile
directly to the user.

"""


    return prompt






# ==================================================
# Save
# ==================================================


def save_context(context):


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
# Public function
# ==================================================


def get_cognitive_context():


    context = build_cognitive_context()


    save_context(

        context

    )


    return context







# ==================================================
# Test
# ==================================================


def main():


    print("\n")
    print("="*60)
    print("       MindMirror Cognitive Context")
    print("="*60)



    context = get_cognitive_context()



    print(

        json.dumps(

            context,

            indent=2,

            ensure_ascii=False

        )

    )





if __name__ == "__main__":

    main()
