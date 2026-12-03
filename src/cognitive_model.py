"""
Reflecta
Cognitive Model Engine

Builds a long-term representation of user's thinking identity.

Combines:
- Memory history
- Thinking profile
- Insights
- Evolution

Creates:
- Cognitive identity
- Dominant traits
- Mental loops
- Strengths
- Challenges
- Growth direction

"""


import json
from pathlib import Path
from datetime import datetime
from collections import Counter


# ==================================================
# Files
# ==================================================


MEMORY_FILE = Path("memory.json")
PROFILE_FILE = Path("thinking_profile.json")
INSIGHTS_FILE = Path("insights.json")
EVOLUTION_FILE = Path("evolution.json")

MODEL_FILE = Path("cognitive_model.json")



# ==================================================
# Cognitive meanings
# ==================================================


PATTERN_ANALYSIS = {


    "comparison_thinking": {

        "trait":
        "high external benchmarking",

        "strength":
        "Strong awareness of standards and excellence.",

        "challenge":
        "May underestimate personal progress by comparing timelines."

    },


    "self_doubt": {

        "trait":
        "high self evaluation",

        "strength":
        "Ability to question and improve oneself.",

        "challenge":
        "Can create unnecessary uncertainty."

    },


    "emotional_reasoning": {

        "trait":
        "emotion influenced interpretation",

        "strength":
        "High emotional awareness.",

        "challenge":
        "Feelings may sometimes appear as facts."

    },


    "future_uncertainty": {

        "trait":
        "future oriented thinking",

        "strength":
        "Ability to anticipate risks.",

        "challenge":
        "Future scenarios may become sources of anxiety."

    },


    "perfectionism": {

        "trait":
        "high standards",

        "strength":
        "Strong desire for quality.",

        "challenge":
        "Progress may feel insufficient."

    },


    "progress_awareness": {

        "trait":
        "growth monitoring",

        "strength":
        "Tracks personal development.",

        "challenge":
        "May focus heavily on improvement."

    }

}




# ==================================================
# Load JSON
# ==================================================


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





# ==================================================
# Extract patterns
# ==================================================


def extract_patterns():


    data = load_json(
        PROFILE_FILE
    )


    patterns = {}


    if "patterns" in data:

        patterns = data["patterns"]


    return patterns





# ==================================================
# Build cognitive identity
# ==================================================


def build_identity(patterns):


    if not patterns:


        return "Not enough cognitive history yet."



    strongest = max(
        patterns,
        key=patterns.get
    )



    identities = {


        "comparison_thinking":
        "A highly ambitious thinker who measures growth through external standards.",


        "self_doubt":
        "A reflective thinker who constantly evaluates personal ability.",


        "perfectionism":
        "A quality-driven thinker with strong internal standards.",


        "future_uncertainty":
        "A future-oriented thinker who analyzes possible outcomes.",


        "emotional_reasoning":
        "An introspective thinker strongly aware of internal emotions."

    }



    return identities.get(
        strongest,
        "A reflective analytical thinker."
    )





# ==================================================
# Generate traits
# ==================================================


def generate_traits(patterns):


    traits=[]


    for pattern in patterns:


        if pattern in PATTERN_ANALYSIS:


            traits.append(

                PATTERN_ANALYSIS[pattern]["trait"]

            )


    return traits[:5]






# ==================================================
# Strength analysis
# ==================================================


def generate_strengths(patterns):


    strengths=[]


    for pattern in patterns:


        if pattern in PATTERN_ANALYSIS:


            strengths.append(

                PATTERN_ANALYSIS[pattern]["strength"]

            )


    return strengths[:5]





# ==================================================
# Challenges
# ==================================================


def generate_challenges(patterns):


    challenges=[]


    for pattern in patterns:


        if pattern in PATTERN_ANALYSIS:


            challenges.append(

                PATTERN_ANALYSIS[pattern]["challenge"]

            )


    return challenges[:5]





# ==================================================
# Mental loops
# ==================================================


def generate_loops(patterns):


    loops=[]


    for name,count in patterns.items():


        if count >= 2:


            loops.append(

                {

                    "loop":
                    name,


                    "frequency":
                    count,


                    "description":
                    PATTERN_ANALYSIS.get(
                        name,
                        {}
                    ).get(
                        "challenge",
                        ""
                    )

                }

            )


    return loops





# ==================================================
# Main engine
# ==================================================


def generate_cognitive_model():


    patterns = extract_patterns()



    model = {


        "generated_at":

        datetime.now().isoformat(
            timespec="seconds"
        ),



        "cognitive_identity":

        build_identity(
            patterns
        ),



        "dominant_patterns":

        sorted(

            [

                {

                    "pattern":k,

                    "frequency":v

                }

                for k,v in patterns.items()

            ],

            key=lambda x:x["frequency"],

            reverse=True

        ),



        "thinking_traits":

        generate_traits(
            patterns
        ),



        "strengths":

        generate_strengths(
            patterns
        ),



        "challenges":

        generate_challenges(
            patterns
        ),



        "mental_loops":

        generate_loops(
            patterns
        ),



        "growth_direction":

        "Move from automatic patterns toward conscious observation and intentional thinking."

    }



    with open(
        MODEL_FILE,
        "w",
        encoding="utf-8"
    ) as f:


        json.dump(

            model,

            f,

            indent=2,

            ensure_ascii=False

        )



    return model





# ==================================================
# Run
# ==================================================


def main():


    print("\n")
    print("="*60)
    print("        MindMirror Cognitive Model")
    print("="*60)


    result = generate_cognitive_model()


    print(

        json.dumps(

            result,

            indent=2,

            ensure_ascii=False

        )

    )





if __name__ == "__main__":

    main()
