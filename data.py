# Subjects and student conflicts (Adjacency List)

subjects = ["Maths", "Physics", "Chemistry", "Biology", "English"]

# If two subjects share students → conflict
conflicts = {
    "Maths": ["Physics", "Chemistry"],
    "Physics": ["Maths", "Biology"],
    "Chemistry": ["Maths", "Biology"],
    "Biology": ["Physics", "Chemistry"],
    "English": []  # No conflicts
}