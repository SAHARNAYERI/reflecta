import json
from pathlib import Path
from collections import Counter
from datetime import datetime


MEMORY_FILE = Path("memory.json")



def load_memory():

    if not MEMORY_FILE.exists():
        return []

    try:

        with open(
            MEMORY_FILE,
            "r",
            encoding="utf-8"
        ) as f:

            data = json.load(f)

            if isinstance(data, list):
                return data

            return []

    except Exception:

        return []



def extract_patterns():

    memories = load_memory()

    patterns = []

    for item in memories:

        response = item.get(
            "response",
            {}
        )

        pattern = response.get(
            "thinking_pattern",
            ""
        )

        if pattern:
            patterns.append(pattern)


    return Counter(patterns)



def get_pattern_summary():

    patterns = extract_patterns()


    if not patterns:

        return (
            "No repeated thinking patterns detected."
        )


    result = []

    for pattern, count in patterns.most_common(5):

        result.append(
            {
                "pattern": pattern,
                "frequency": count
            }
        )


    return json.dumps(
        result,
        indent=2,
        ensure_ascii=False
    )



def get_thinking_profile():


    memories = load_memory()

    total = len(memories)

    patterns = extract_patterns()


    profile = {

        "total_reflections": total,

        "dominant_patterns": [
            {
                "name": p,
                "frequency": c
            }

            for p, c in patterns.most_common(5)
        ],

        "generated_at":
            datetime.now().isoformat(
                timespec="seconds"
            )

    }


    return profile



if __name__ == "__main__":


    print(
        "Reflecta Thinking Profile\n"
    )


    print(

        json.dumps(
            get_thinking_profile(),
            indent=2,
            ensure_ascii=False
        )

    )