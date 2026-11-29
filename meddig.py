diseases = {
    "Common Cold": ["sneezing", "runny nose", "sore throat", "cough"],
    "Flu": ["fever", "body ache", "cough", "headache", "tiredness"],
    "Malaria": ["fever", "chills", "sweating", "headache", "vomiting"],
    "Dengue": ["fever", "rash", "joint pain", "headache", "eye pain"],
    "Typhoid": ["fever", "stomach pain", "weakness", "headache", "loss of appetite"],
    "COVID-19": ["fever", "dry cough", "loss of smell", "tiredness", "breathing problem"],
    "Jaundice": ["yellow eyes", "dark urine", "tiredness", "vomiting", "loss of appetite"],
    "Asthma": ["wheezing", "breathing problem", "chest tightness", "cough"],
    "Migraine": ["headache", "nausea", "light sensitivity", "vomiting"],
    "Food Poisoning": ["vomiting", "diarrhea", "stomach pain", "fever", "nausea"]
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
    if percent > 0:
        print(name, ":", percent, "%")
    if percent > best_score:
        best_score = percent
        best = name

if best_score == 0:
    print("No disease matched")
else:
    print("Most likely disease:", best)