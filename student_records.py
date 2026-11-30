student_record = {
    "record1": {"name": "Nina", "class": "V", "subject_integration" : "engish, math, science"},
    "record2": {"name": "Reet", "class": "V", "subject_integration" : "engish, math, science"},
    "record3": {"name": "Eva", "class": "V", "subject_integration" : "engish, math, science"},
    "record4": {"name": "Anya", "class": "V", "subject_integration" : "engish, math, science"}, }

result = {}
seen_keys = []
for student_id, details in student_record.items():
    unique_key = (details["name"], details ["class"], details["subject_integration"])

    if unique_key not in seen_keys:
        seen_keys.append(unique_key)
        result [student_id] = details

for k,v in result.items ():
    print(k,":",v)