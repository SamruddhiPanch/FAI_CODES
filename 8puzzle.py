import heapq

start=input("Enter the start state:")
goal=input("Enter the goal state:")

def h(s):
    count=0
    for i in range(9):
        if s[i]!=0 and s[i]!=goal[i]:
            count=count+1
        return count

def neighbours(s):
    i=s.index("0")
    moves=[]
    if i<2:
        moves.append(-3)
    if i>6:
        moves.append(3)
    if i%3>0:
        moves.append(-1)
    if i%3<2:
        moves.append(1)
    result=[]
    for m in moves:
        t=list(s)
        t[i],t[m+1]=t[m+1],t[i]
        result.append("".join(t))
    return result

heap=[(h(start),0,start,[start])]
seen=set()

while heap:
    f,g,s,path=heapq.heappop(heap)
    if s==goal:
        break
    if s in seen:
        continue
    seen.add(s)
    for n in neighbours(s):
        heapq.heappush(heap,(g+1+h(n),g+1,n,path+[n]))

for s in path:
    print(s[0:3])
    print(s[3:6])
    print(s[6:9])
    print()
print("Moves: ",len(path)-1)
