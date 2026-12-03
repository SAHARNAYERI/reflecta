"""
============================================================
Reflecta
Advanced Cognitive Profile Engine

Creates long term user cognitive model.

Features:
- Pattern tracking
- Emotional tracking
- Growth tracking
- Personality evolution
- Cognitive trends

============================================================
"""


from pathlib import Path
from datetime import datetime
from collections import Counter
import json



PROFILE_PATH = Path(
    "cognitive_profile.json"
)




# ============================================================
# Default Profile
# ============================================================


def default_profile():

    return {


        "created_at":
        now(),


        "updated_at":
        now(),


        "total_reflections":
        0,


        "patterns":
        {},


        "emotions":
        {},


        "strengths":
        [],


        "challenges":
        [],


        "growth_history":
        [],


        "recent_thoughts":
        [],


        "personality_summary":
        ""

    }






# ============================================================
# Time
# ============================================================


def now():

    return datetime.now().isoformat(
        timespec="seconds"
    )






# ============================================================
# Load
# ============================================================


def load_profile():


    if not PROFILE_PATH.exists():

        return default_profile()



    try:


        with open(
            PROFILE_PATH,
            "r",
            encoding="utf-8"
        ) as f:


            return json.load(f)



    except:


        return default_profile()








# ============================================================
# Save
# ============================================================


def save_profile(profile):


    with open(
        PROFILE_PATH,
        "w",
        encoding="utf-8"
    ) as f:


        json.dump(

            profile,

            f,

            indent=4,

            ensure_ascii=False

        )








# ============================================================
# Normalize
# ============================================================


def clean_list(value):


    if isinstance(value,list):

        return value


    if isinstance(value,str):

        return [

            x.strip()

            for x in value.split(",")

            if x.strip()

        ]



    return []









# ============================================================
# Update Profile
# ============================================================


def update_profile(

        thought,

        analysis

):


    profile = load_profile()



    profile["total_reflections"] += 1



    patterns = clean_list(

        analysis.get(
            "thinking_patterns",
            []
        )

    )



    emotions = clean_list(

        analysis.get(
            "emotions",
            []
        )

    )





    # -------------------------
    # Pattern Memory
    # -------------------------


    for p in patterns:


        if p not in profile["patterns"]:

            profile["patterns"][p]=0



        profile["patterns"][p]+=1





    # -------------------------
    # Emotion Memory
    # -------------------------


    for e in emotions:


        if e not in profile["emotions"]:

            profile["emotions"][e]=0



        profile["emotions"][e]+=1





    # -------------------------
    # Strength Detection
    # -------------------------


    growth = analysis.get(

        "growth_insight",

        ""

    )


    if growth:


        profile["strengths"].append(

            growth

        )





    # -------------------------
    # Challenges
    # -------------------------


    fear = analysis.get(

        "hidden_fear",

        ""

    )


    if fear:


        profile["challenges"].append(

            fear

        )







    # -------------------------
    # History
    # -------------------------


    profile["growth_history"].append({

        "date":
        now(),


        "thought":
        thought,


        "patterns":
        patterns,


        "confidence":
        analysis.get(
            "confidence",
            0
        )

    })







    profile["recent_thoughts"].append({

        "date":
        now(),


        "thought":
        thought

    })





    # Limit memory


    profile["growth_history"] = (
        profile["growth_history"][-100:]
    )


    profile["recent_thoughts"] = (
        profile["recent_thoughts"][-50:]
    )


    profile["strengths"] = (
        profile["strengths"][-20:]
    )


    profile["challenges"] = (
        profile["challenges"][-20:]
    )





    profile["updated_at"]=now()



    profile["personality_summary"] = (
        generate_summary(profile)
    )



    save_profile(profile)



    return profile







# ============================================================
# Summary Generator
# ============================================================


def generate_summary(profile):


    patterns = profile["patterns"]



    if not patterns:

        return "Profile is developing."



    top = sorted(

        patterns.items(),

        key=lambda x:x[1],

        reverse=True

    )[:3]



    result=[]



    for name,count in top:


        if "comparison" in name.lower():

            result.append(
                "Often compares personal progress with others."
            )


        elif "perfection" in name.lower():

            result.append(
                "Has high standards and ambitious goals."
            )


        elif "growth" in name.lower():

            result.append(
                "Shows strong learning motivation."
            )


        else:


            result.append(
                name
            )



    return " ".join(result)







# ============================================================
# Profile For Model
# ============================================================


def get_profile_summary():


    profile=load_profile()



    patterns=sorted(

        profile["patterns"].items(),

        key=lambda x:x[1],

        reverse=True

    )



    emotions=sorted(

        profile["emotions"].items(),

        key=lambda x:x[1],

        reverse=True

    )



    return {


        "total_reflections":

        profile["total_reflections"],



        "dominant_patterns":

        patterns[:5],



        "common_emotions":

        emotions[:5],



        "personality":

        profile["personality_summary"],



        "recent_thoughts":

        profile["recent_thoughts"][-5:]

    }








# ============================================================
# Debug
# ============================================================


if __name__=="__main__":


    print(

        json.dumps(

            get_profile_summary(),

            indent=4,

            ensure_ascii=False

        )

    )