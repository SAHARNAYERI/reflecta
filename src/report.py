"""
Reflecta
Personal Cognitive Report Generator

Creates a human-readable summary
from user's reflection history.
"""


import json
from pathlib import Path
from datetime import datetime
from collections import Counter



MEMORY_FILE = Path("memory.json")

PROFILE_FILE = Path("thinking_profile.json")

INSIGHTS_FILE = Path("insights.json")

REPORT_FILE = Path("personal_report.json")



# -----------------------------------------
# Load JSON safely
# -----------------------------------------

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




# -----------------------------------------
# Analyze memories
# -----------------------------------------

def analyze_memories():

    memories = load_json(
        MEMORY_FILE
    )


    if not isinstance(memories, list):

        memories = []



    patterns = Counter()

    questions = []



    for item in memories:


        pattern = item.get(
            "thinking_pattern",
            ""
        )


        if pattern:

            patterns.update(
                [
                    pattern
                ]
            )


        question = item.get(
            "question",
            ""
        )


        if question:

            questions.append(
                question
            )



    return {

        "total_reflections":
            len(memories),


        "common_patterns":

            [
                {
                    "pattern":p,
                    "frequency":c
                }

                for p,c in patterns.most_common(5)
            ],


        "recent_questions":
            questions[-5:]

    }




# -----------------------------------------
# Generate personality summary
# -----------------------------------------

def generate_identity(data):


    patterns = data.get(
        "common_patterns",
        []
    )


    if not patterns:


        return {

            "thinking_identity":
            "Not enough data yet."

        }



    names = [

        x["pattern"]

        for x in patterns

    ]



    identity = []



    if any(
        "comparison" in x.lower()
        for x in names
    ):

        identity.append(
            "Highly self-evaluative thinker"
        )



    if any(
        "future" in x.lower()
        for x in names
    ):

        identity.append(
            "Future-oriented planner"
        )



    if any(
        "perfection" in x.lower()
        for x in names
    ):

        identity.append(
            "High standard achiever"
        )



    if not identity:

        identity.append(
            "Reflective analytical thinker"
        )



    return {

        "thinking_identity":
            identity

    }




# -----------------------------------------
# Create report
# -----------------------------------------

def create_report():


    memory_data = analyze_memories()


    identity = generate_identity(
        memory_data
    )



    report = {


        "Reflecta_Report":


        {


            "generated_at":

            datetime.now().isoformat(
                timespec="seconds"
            ),



            "summary":

            memory_data,



            "personality":

            identity,



            "interpretation":

            {


                "strength":

                "Strong awareness of internal thoughts and patterns.",



                "challenge":

                "Some thoughts may be influenced by repeated mental patterns.",



                "direction":

                "Continue observing changes instead of judging thoughts."

            }

        }

    }



    with open(
        REPORT_FILE,
        "w",
        encoding="utf-8"
    ) as f:


        json.dump(

            report,

            f,

            indent=2,

            ensure_ascii=False

        )



    return report





# -----------------------------------------
# Main
# -----------------------------------------


def main():


    print("\n")
    print("="*55)
    print(
        "        Reflecta Personal Report"
    )
    print("="*55)



    report = create_report()



    print(

        json.dumps(

            report,

            indent=2,

            ensure_ascii=False

        )

    )




if __name__ == "__main__":

    main()
