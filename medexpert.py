diseases = {
    "Common Cold": ["sneezing", "runny nose", "cough"],
    "Malaria": ["fever", "chills", "sweating"],
    "Migraine": ["headache", "nausea", "light sensitivity"]
}
symptoms = []
for s in input("Enter symptoms separated by comma: ").lower().split(","):
    symptoms.append(s.strip())
best = ""
best_score = 0
for name in diseases:
    count = 0
    for s in diseases[name]:
        if s in symptoms:
            count = count + 1
    percent = round(count * 100 / len(diseases[name]))
    if percent > best_score:
        best_score = percent
        best = name
if best_score == 0:
    print("No disease matched")
else:
    print("Most likely disease:", best, best_score, "%")