import heapq
from collections import defaultdict

times=[]
k=int(input())
n=int(input())
#and then input data by some loop


"""
main code below
"""
point=defaultdict(list)    
for sub, obj,weight in times:
    point[sub].append((weight,obj))
went={}
next_step=[(0,k)]#put went path weight in this queue, so heappop will compare all leave(the path that child has not been called) and get the minimum one
#next_step means every leave possible to walk because we walked his parent
while next_step:
    weight,me=heapq.heappop(next_step)
    if me in went:
        continue
    #minimum node walk first, from every path of leave found walk minimum one, therefore we can always get the minimum path: its a greedy
    went[me]=weight#minimum one did not puted in, so we put
    for weight,child in point[me]:#we shortest, try to add our leave in to queue
        heapq.heappush(next_step,(went[me]+weight,child))

if len(went)!=n:
    print(-1)
print(max(went.values()))