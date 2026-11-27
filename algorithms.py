import heapq
from math import inf

def key(p): return (-p['priority'], p['deadline'], p['id'])
def merge_sort(a):
    if len(a)<2: return a[:]
    l,r=merge_sort(a[:len(a)//2]),merge_sort(a[len(a)//2:]); out=[]; i=j=0
    while i<len(l) and j<len(r):
        if key(l[i])<=key(r[j]): out.append(l[i]); i+=1
        else: out.append(r[j]); j+=1
    return out+l[i:]+r[j:]
def quick_sort(a):
    if len(a)<2: return a[:]
    p=key(a[len(a)//2]); return quick_sort([x for x in a if key(x)<p])+[x for x in a if key(x)==p]+quick_sort([x for x in a if key(x)>p])
def bubble_sort(a):
    a=a[:]
    for i in range(len(a)-1):
        changed=False
        for j in range(len(a)-1-i):
            if key(a[j])>key(a[j+1]): a[j],a[j+1]=a[j+1],a[j]; changed=True
        if not changed: break
    return a

def knapsack(a,W):
    if W<0 or any(p['weight']<=0 for p in a): raise ValueError('Invalid weight or capacity')
    dp=[[0]*(W+1) for _ in range(len(a)+1)]
    for i,p in enumerate(a,1):
        for w in range(W+1):
            dp[i][w]=dp[i-1][w]
            if p['weight']<=w: dp[i][w]=max(dp[i][w],p['value']+dp[i-1][w-p['weight']])
    w=W; chosen=[]
    for i in range(len(a),0,-1):
        if dp[i][w]!=dp[i-1][w]: chosen.append(a[i-1]); w-=a[i-1]['weight']
    return chosen[::-1],dp

def dijkstra(g,s):
    d={v:inf for v in g}; prev={}; d[s]=0; q=[(0,s)]
    while q:
        cost,u=heapq.heappop(q)
        if cost!=d[u]: continue
        for v,w in g[u].items():
            if w<0: raise ValueError('Negative edge')
            if cost+w<d[v]: d[v]=cost+w; prev[v]=u; heapq.heappush(q,(d[v],v))
    return d,prev

def route(g,stops,start='Depot'):
    remaining=set(stops)-{start}; cache={s:dijkstra(g,s) for s in remaining|{start}}; current=start; order=[start]; walk=[start]; total=0
    while remaining or current!=start:
        d,prev=cache[current]; nxt=min(remaining,key=lambda x:(d[x],x)) if remaining else start
        if d[nxt]==inf: raise ValueError('Unreachable destination')
        leg=[nxt]
        while leg[-1]!=current: leg.append(prev[leg[-1]])
        walk.extend(leg[::-1][1:]); total+=d[nxt]; order.append(nxt); remaining.discard(nxt); current=nxt
    return order,walk,total
