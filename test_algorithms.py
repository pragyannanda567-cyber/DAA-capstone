import unittest,itertools
from demo import *
class Tests(unittest.TestCase):
 def test_sort(self):
  a=load(12)
  for f in (merge_sort,quick_sort,bubble_sort): self.assertEqual(f(a),sorted(a,key=key))
 def test_dp(self):
  a=load(12); c,dp=knapsack(a,25); best=max(sum(p['value'] for p in s) for k in range(13) for s in itertools.combinations(a,k) if sum(p['weight'] for p in s)<=25); self.assertEqual(dp[-1][-1],best); self.assertEqual(sum(p['value'] for p in c),best); self.assertLessEqual(sum(p['weight'] for p in c),25)
 def test_route(self):
  g=graph(); d,_=dijkstra(g,'Depot'); self.assertEqual(d['B'],6); order,walk,km=route(g,['A','F']); self.assertEqual(set(order),{'Depot','A','F'}); self.assertEqual(km,sum(g[a][b] for a,b in zip(walk,walk[1:]))); self.assertEqual(walk[-1],'Depot')
 def test_empty(self):
  self.assertEqual(route(graph(),[]),(['Depot'],['Depot'],0)); self.assertEqual(knapsack(load(12),0)[0],[])
if __name__=='__main__': unittest.main()
