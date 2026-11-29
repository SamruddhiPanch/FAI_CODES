current=input("Enter current state (eg. CA,B):")
final=input("Enter goal state (eg. CBA):")

state={{"handempty",}}
for t in current.split(","):
    state.add(("ontable", t[0]))
    state.add(("clear", t[-1]))
    for i in range(1, len(t)):
        state.add(("on", t[i], t[i-1]))

goal = []
for t in final.split(","):
    for i in range(1, len(t)):
        goal.append(("on", t[i], t[i-1]))

plan = []

def show(f):
    if len(f) == 1:
        return f[0]
    return f[0] + "(" + ",".join(f[1:]) + ")"

def act(name, x, y):
    if y:
        return name + "(" + x + "," + y + ")"
    return name + "(" + x + ")"

def op(name, x, y):
    if name == "pickup":
        pre = [("ontable",x), ("clear",x), ("handempty",)]
        add = [("holding",x)]
        dele = [("ontable",x), ("clear",x), ("handempty",)]
    elif name == "putdown":
        pre = [("holding",x)]
        add = [("ontable",x), ("clear",x), ("handempty",)]
        dele = [("holding",x)]
    elif name == "stack":
        pre = [("clear",y), ("holding",x)]
        add = [("on",x,y), ("clear",x), ("handempty",)]
        dele = [("holding",x), ("clear",y)]
    else:
        pre = [("on",x,y), ("clear",x), ("handempty",)]
        add = [("holding",x), ("clear",y)]
        dele = [("on",x,y), ("clear",x), ("handempty",)]
    return pre, add, dele

def choose(g):
    if g[0] == "on":
        return "stack", g[1], g[2]
    if g[0] == "holding":
        if ("ontable", g[1]) in state:
            return "pickup", g[1], None
        for f in state:
            if f[0] == "on" and f[1] == g[1]:
                return "unstack", g[1], f[2]
    if g[0] == "clear":
        for f in state:
            if f[0] == "on" and f[2] == g[1]:
                return "unstack", f[1], g[1]
    if g[0] == "handempty":
        for f in state:
            if f[0] == "holding":
                return "putdown", f[1], None
    return "putdown", g[1], None

def achieve(g, d):
    if g in state:
        return
    pad = "  " * d
    print(pad + "Goal", show(g), "is not true")
    name, x, y = choose(g)
    print(pad + "Operator chosen:", act(name, x, y))
    pre, add, dele = op(name, x, y)
    for p in pre:
        achieve(p, d + 1)
    print(pad + "DO:", act(name, x, y))
    plan.append(act(name, x, y))
    state.difference_update(dele)
    state.update(add)

for g in goal:
    achieve(g, 0)
print("Plan:", plan)
print("Final state:", sorted(show(f) for f in state))