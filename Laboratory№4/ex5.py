pupils=[
    {"name": "Madkid", "score": 85, "attempts": 3},
    {"name": "Krug", "score": 90, "attempts": 2},
    {"name": "Macan", "score": 40, "attempts": 1},
]
passed_pupils = []
for pupil in pupils:
    if pupil["score"] >= 60 and pupil["attempts"] <= 3:
        passed_pupils.append(pupil["name"])

passed_pupils_ver2=[
    pupil["name"] 
    for pupil in pupils 
    if pupil["score"] >= 60 and pupil["attempts"] <= 3
]
print("Passed pupils:", passed_pupils)
print("Passed pupils (version 2):", passed_pupils_ver2)