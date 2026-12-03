"""
============================================================
Reflecta
Cognitive Evolution Engine v1.0

Analyzes user's mental evolution over time.

Features:

- Pattern change detection
- Emotional evolution
- Growth tracking
- Improvement detection
- Cognitive timeline
- Long term progress summary

============================================================
"""


import json
from pathlib import Path
from datetime import datetime
from collections import Counter



# ============================================================
# Configuration
# ============================================================


PROFILE_FILE = Path(
    "thinking_profile.json"
)


EVOLUTION_FILE = Path(
    "evolution.json"
)





# ============================================================
# Safe Loader
# ============================================================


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


    except:

        return {}






# ============================================================
# Save Evolution
# ============================================================


def save_json(
        path,
        data
):

    with open(
        path,
        "w",
        encoding="utf-8"
    ) as f:


        json.dump(

            data,

            f,

            indent=4,

            ensure_ascii=False

        )






# ============================================================
# Pattern Analyzer
# ============================================================


def analyze_patterns(history):


    patterns=[]


    for item in history:


        pattern=item.get(
            "pattern",
            ""
        )


        if pattern:

            patterns.append(
                pattern
            )



    counter=Counter(
        patterns
    )


    return counter






# ============================================================
# Emotional Analyzer
# ============================================================


def analyze_emotions(history):


    emotions=[]


    for item in history:


        emotion=item.get(
            "emotion",
            ""
        )


        if emotion:

            emotions.append(
                emotion
            )



    return Counter(
        emotions
    )






# ============================================================
# Detect Growth
# ============================================================


def detect_growth(history):


    if len(history)<3:

        return [
            "Not enough reflections to detect evolution."
        ]



    first_half = history[:len(history)//2]


    second_half = history[len(history)//2:]



    first_patterns = analyze_patterns(
        first_half
    )


    second_patterns = analyze_patterns(
        second_half
    )



    insights=[]



    for pattern,count in second_patterns.items():


        old = first_patterns.get(
            pattern,
            0
        )


        if count > old:


            insights.append(

                f"{pattern} increased over time."

            )



    for pattern,count in first_patterns.items():


        new = second_patterns.get(
            pattern,
            0
        )


        if new < count:


            insights.append(

                f"{pattern} appears less frequently now."

            )



    if not insights:


        insights.append(

            "Thinking patterns remain relatively stable."

        )



    return insights






# ============================================================
# Cognitive Direction
# ============================================================


def calculate_direction(patterns):


    positive=[

        "growth",

        "learning",

        "improvement",

        "confidence"

    ]


    negative=[

        "self doubt",

        "comparison",

        "fear",

        "perfectionism"

    ]



    score=0



    for p,count in patterns.items():


        text=p.lower()



        for item in positive:

            if item in text:

                score+=count



        for item in negative:

            if item in text:

                score-=count



    if score>2:

        return "Positive cognitive development"


    elif score< -2:

        return "Needs emotional regulation and self-awareness"


    else:

        return "Balanced cognitive state"






# ============================================================
# Main Evolution Builder
# ============================================================


def build_evolution():



    profile = load_json(

        PROFILE_FILE

    )



    history = profile.get(

        "reflection_history",

        []

    )



    patterns = analyze_patterns(

        history

    )


    emotions = analyze_emotions(

        history

    )



    evolution = {


        "version":

        "1.0",



        "generated_at":

        datetime.now().isoformat(
            timespec="seconds"
        ),



        "total_reflections":

        len(history),




        "dominant_patterns":

        [

            {

                "pattern":key,

                "frequency":value

            }

            for key,value

            in patterns.most_common(10)

        ],




        "dominant_emotions":

        [

            {

                "emotion":key,

                "frequency":value

            }

            for key,value

            in emotions.most_common(10)

        ],




        "detected_evolution":

        detect_growth(

            history

        ),




        "cognitive_direction":

        calculate_direction(

            patterns

        )

    }



    save_json(

        EVOLUTION_FILE,

        evolution

    )



    return evolution







# ============================================================
# Public API
# ============================================================


def get_evolution():

    return build_evolution()







# ============================================================
# Test
# ============================================================


if __name__=="__main__":


    print("\n")
    print("="*60)
    print(" MindMirror Cognitive Evolution Engine ")
    print("="*60)



    result=get_evolution()



    print(

        json.dumps(

            result,

            indent=4,

            ensure_ascii=False

        )

    )