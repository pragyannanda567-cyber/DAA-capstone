import csv, random, time, statistics
from pathlib import Path
from algorithms import *
ROOT=Path(__file__).parent

def load(size):
    with open(ROOT/'data'/f'parcels_{size}.csv') as f:
        return [{k:int(v) if k in ('weight','priority','deadline','value') else v for k,v in p.items()} for p in csv.DictReader(f)]
def graph():
    g={}
    with open(ROOT/'data/roads.csv') as f:
        for p in csv.DictReader(f):
            a,b,w=p['from'],p['to'],int(p['km']); g.setdefault(a,{})[b]=w; g.setdefault(b,{})[a]=w
    return g

def run(size=12,capacity=25):
    a=load(size); g=graph(); times={}
    def timed(name,fn):
        samples=[]
        for _ in range(5):
            t=time.perf_counter(); result=fn(); samples.append((time.perf_counter()-t)*1000)
        times[name]=statistics.median(samples); return result
    ordered=timed('Merge sort',lambda:merge_sort(a)); assert ordered==timed('Quick sort',lambda:quick_sort(a))==timed('Bubble sort',lambda:bubble_sort(a))
    chosen,dp=timed('Knapsack',lambda:knapsack(ordered,capacity)); d,prev=timed('Dijkstra',lambda:dijkstra(g,'Depot')); plan=timed('Route (incl. Dijkstra)',lambda:route(g,[p['destination'] for p in chosen])); return ordered,chosen,dp,d,plan,times
if __name__=='__main__':
    import sys
    size=int(sys.argv[1]) if len(sys.argv)>1 else 12; cap=int(sys.argv[2]) if len(sys.argv)>2 else 25
    a,c,dp,d,(order,walk,km),times=run(size,cap)
    print('COURIEROPT | Delivery optimization'); print('Priority order:',', '.join(p['id'] for p in a)); print('Selected:',', '.join(p['id'] for p in c)); print('Weight:',sum(p['weight'] for p in c),'/',cap,'kg'); print('Optimal value:',dp[-1][-1]); print('Depot distances:',d); print('Delivery order:',' -> '.join(order)); print('Road walk:',' -> '.join(walk)); print('Distance:',km,'km'); print('Median runtime (ms):',times)
