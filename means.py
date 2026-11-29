state={"A":"Table","B":"Table","C":"Table"}
goal={"B":"C","A":"B"}
def clear(b):
    for x in state:
        if state[x]==b:
            print("Sub-goal:clear",b,"->remove",x,"to table")
            state[x]="Table"

for b in goal:
    if state[b]!=goal[b]:
        print("Difference:",b,"is on",state[b],"but goal is on", goal[b])
        print("Operator :move",b,"onto",goal[b])
        clear(b)
        clear(goal[b])
        print("DO: pick up", b, "and stack on", goal[b])
        state[b]=goal[b]
print("Final State:",state)