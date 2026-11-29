disease={
    "Cold": ["sneezing","cough"],
    "Malaria":["fever","chills"],
    "Migrane":["headache","nausea"]
}

s=input("Enter symptoms (like fever chills): ").split(" ")

best=""
top=0
for d in disease:
    count=0
    for x in disease[d]:
        if x in s:
            count+=1
        if count>top:
            top=count
            best=d
if top==0:
    print("No disease found")
else: 
    print("You may have:",best)
