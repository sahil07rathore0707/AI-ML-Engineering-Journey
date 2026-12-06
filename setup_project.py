
from pathlib import Path

# Automatically use the current repository directory
BASE_DIR = Path.cwd()

# Folder structure
folders = [
    "01-Python-Engineering/Day-01",
    "01-Python-Engineering/Day-02",
    "01-Python-Engineering/Day-03",
    "02-SQL",
    "03-DSA",
    "04-Machine-Learning",
    "05-Deep-Learning",
    "06-Generative-AI",
    "07-AI-Agents",
    "08-MLOps"
]

# Initial files and their contents
files = {
    "01-Python-Engineering/Day-01/oop_basics.py":
        "# Day 1 - Python OOP\n",

    "01-Python-Engineering/Day-01/assignments.py":
        "# Day 1 - Assignments\n",

    "01-Python-Engineering/Day-01/README.md":
        "# Day 1: Python OOP\n\nLearning notes and assignments.\n",

    "01-Python-Engineering/Day-02/README.md":
        "# Day 2\n",

    "01-Python-Engineering/Day-03/README.md":
        "# Day 3\n",

    "02-SQL/README.md":
        "# SQL Practice\n",

    "03-DSA/README.md":
        "# Data Structures and Algorithms\n",

    "04-Machine-Learning/README.md":
        "# Machine Learning\n",

    "05-Deep-Learning/README.md":
        "# Deep Learning\n",

    "06-Generative-AI/README.md":
        "# Generative AI\n",

    "07-AI-Agents/README.md":
        "# AI Agents\n",

    "08-MLOps/README.md":
        "# MLOps and Deployment\n"
}

# Create folders
for folder in folders:
    (BASE_DIR / folder).mkdir(parents=True, exist_ok=True)

# Create files without overwriting existing files
for filename, content in files.items():
    file_path = BASE_DIR / filename
    file_path.parent.mkdir(parents=True, exist_ok=True)

    if not file_path.exists():
        file_path.write_text(content, encoding="utf-8")

print("\nProject structure created successfully!")
print("Repository:", BASE_DIR)
print("Folders created:", len(folders))
print("Files checked:", len(files))
