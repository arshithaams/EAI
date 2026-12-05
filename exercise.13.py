import re

# Study materials stored inside the program
study_materials = [
    {
        "Topic": "Python",
        "Concept": "Functions",
        "Explanation": "Functions are reusable blocks of code that perform a specific task.",
        "Keywords": "function definition call return",
        "Quiz_Question": "What is a function?",
        "Difficulty": "Easy",
        "Answer": "A reusable block of code."
    },
    {
        "Topic": "Python",
        "Concept": "List",
        "Explanation": "A list stores multiple values in a single variable.",
        "Keywords": "list array collection",
        "Quiz_Question": "Which brackets are used for lists?",
        "Difficulty": "Easy",
        "Answer": "Square brackets []"
    },
    {
        "Topic": "Python",
        "Concept": "Dictionary",
        "Explanation": "A dictionary stores data as key-value pairs.",
        "Keywords": "dictionary key value mapping",
        "Quiz_Question": "What does a dictionary store?",
        "Difficulty": "Medium",
        "Answer": "Key-value pairs."
    }
]

# Function to tokenize text
def tokenize(text):
    return set(re.findall(r"[a-zA-Z]+", str(text).lower()))

# Function to find best matching material
def retrieve_material(query):
    query_words = tokenize(query)
    scores = []

    for material in study_materials:
        searchable_text = (
            material["Topic"] + " " +
            material["Concept"] + " " +
            material["Explanation"] + " " +
            material["Keywords"]
        )

        material_words = tokenize(searchable_text)
        score = len(query_words & material_words)

        scores.append(score)

    best_score = max(scores)

    if best_score == 0:
        return None

    best_index = scores.index(best_score)
    return study_materials[best_index]

# Study assistant
def study_assistant(query):
    material = retrieve_material(query)

    if material is None:
        print("\nNo matching material found.")
        return

    print("\n----- PERSONALIZED STUDY NOTES -----")
    print("Topic :", material["Topic"])
    print("Concept :", material["Concept"])
    print("Explanation :", material["Explanation"])

    print("\n----- QUICK QUIZ -----")
    print("Question :", material["Quiz_Question"])
    print("Difficulty :", material["Difficulty"])
    print("Answer :", material["Answer"])

# Main program
print("Available Concepts:")
for item in study_materials:
    print("-", item["Concept"])

query = input("\nEnter a topic or concept to study: ")

study_assistant(query)

print("\nStudy assistant session completed.")
