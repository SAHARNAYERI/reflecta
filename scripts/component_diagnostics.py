import os
import subprocess


modules = [
    "src.profile",
    "src.evolution",
    "src.cognitive_model",
    "src.cognitive_context",
    "src.semantic_context"
]


print("\n" + "="*60)
print("        Reflecta Component Diagnostics")
print("="*60)


for module in modules:

    print("\n")
    print("="*60)
    print(f"Running: {module}")
    print("="*60)

    try:
        subprocess.run(
            ["python", "-m", module],
            check=True
        )

    except Exception as e:
        print("Error:", e)


print("\n")
print("="*60)
print("        Diagnostics Finished")
print("="*60)
