"""Deterministic campus pooling prototype. All catalogue and cost data are synthetic."""
from itertools import product

MENU = [
 {'id':'v1','restaurant':'Campus Kitchen','name':'Veg rice bowl','diet':'veg','price':99},
 {'id':'n1','restaurant':'Campus Kitchen','name':'Chicken rice bowl','diet':'nonveg','price':139},
 {'id':'v2','restaurant':'Campus Kitchen','name':'Paneer wrap','diet':'veg','price':119},
 {'id':'n2','restaurant':'Campus Kitchen','name':'Chicken wrap','diet':'nonveg','price':119},
 {'id':'v3','restaurant':'Spice Stop','name':'Dal and rice','diet':'veg','price':89},
 {'id':'n3','restaurant':'Spice Stop','name':'Chicken biryani','diet':'nonveg','price':149},
 {'id':'v4','restaurant':'Spice Stop','name':'Veg biryani','diet':'veg','price':109},
 {'id':'n4','restaurant':'Spice Stop','name':'Egg rice','diet':'nonveg','price':105},
]
WINDOWS=['18:30–19:00','19:30–20:00','20:30–21:00']
HUBS=['Hostel A gate','Hostel B gate','Main gate']
DEMO=[{'name':f'Student {i+1}','budget':b,'diet':d,'hub':h,'window':w} for i,(b,d,h,w) in enumerate([
 (120,'veg',HUBS[0],WINDOWS[1]),(150,'nonveg',HUBS[0],WINDOWS[1]),(130,'veg',HUBS[0],WINDOWS[1]),(145,'nonveg',HUBS[0],WINDOWS[1]),(110,'veg',HUBS[0],WINDOWS[1]),(160,'nonveg',HUBS[0],WINDOWS[1]),(125,'veg',HUBS[1],WINDOWS[2]),(145,'nonveg',HUBS[1],WINDOWS[2]),(115,'veg',HUBS[1],WINDOWS[2]),(155,'nonveg',HUBS[1],WINDOWS[2]),(90,'veg',HUBS[2],WINDOWS[0]),(130,'nonveg',HUBS[2],WINDOWS[0])])]

def validate(r):
 if not isinstance(r,dict): raise ValueError('Invalid request')
 name=r.get('name',''); b=r.get('budget')
 if not isinstance(name,str) or not name.strip() or len(name)>60: raise ValueError('Name must be 1–60 characters')
 if type(b) is not int or not 50<=b<=1000: raise ValueError('Budget must be a whole number from 50 to 1000')
 if r.get('diet') not in ('veg','nonveg') or r.get('hub') not in HUBS or r.get('window') not in WINDOWS: raise ValueError('Invalid diet, hub or window')
 return {k:r[k] for k in ('name','budget','diet','hub','window')}

def optimize(requests, individual_fee=30, trip_cost=45, discount_pct=5, capacity=6, min_pool=3):
 for x,lo,hi in [(individual_fee,0,100),(trip_cost,0,300),(discount_pct,0,30),(capacity,3,8),(min_pool,2,8)]:
  if type(x) is not int or not lo<=x<=hi: raise ValueError('Scenario setting out of range')
 if min_pool>capacity: raise ValueError('Minimum pool exceeds capacity')
 if len(requests)>60: raise ValueError('Maximum 60 requests')
 requests=[validate(r) for r in requests]; groups={}
 for i,r in enumerate(requests): groups.setdefault((r['hub'],r['window']),[]).append(i)
 pools=[]; served=set()
 # Greedy bounded matching: compare restaurant-specific feasible group sizes, maximize served then savings.
 for (hub,window),ids in groups.items():
  remaining=set(ids)
  while len(remaining)>=min_pool:
   candidates=[]
   for restaurant in sorted({m['restaurant'] for m in MENU}):
    for n in range(min(capacity,len(remaining)),min_pool-1,-1):
     fee=(trip_cost+n-1)//n
     eligible=[]
     for i in sorted(remaining):
      r=requests[i]; options=[m for m in MENU if m['restaurant']==restaurant and m['diet']==r['diet']]
      if not options: continue
      m=min(options,key=lambda m:m['price']); food=(m['price']*(100-discount_pct)+99)//100; total=food+fee
      if total<=r['budget']:
       eligible.append({'id':i,'name':r['name'],'diet':r['diet'],'budget':r['budget'],'meal':m['name'],'list_price':m['price'],'food':food,'fee':fee,'total':total,'baseline':m['price']+individual_fee,'saving':m['price']+individual_fee-total})
     if len(eligible)>=n:
      chosen=sorted(eligible,key=lambda x:(-x['saving'],x['id']))[:n]
      candidates.append((n,sum(x['saving'] for x in chosen),restaurant,chosen))
   if not candidates: break
   n,savings,restaurant,chosen=max(candidates,key=lambda x:(x[0],x[1],x[2]))
   if savings<0: break
   pools.append({'id':len(pools)+1,'hub':hub,'window':window,'restaurant':restaurant,'members':chosen,'trip_cost':trip_cost,'total':sum(x['total'] for x in chosen),'saving':savings})
   used={x['id'] for x in chosen}; served.update(used); remaining-=used
 unmatched=[dict(r,reason='No feasible pooled meal under current budget, window and pool-size constraints') for i,r in enumerate(requests) if i not in served]
 members=[m for p in pools for m in p['members']]; baseline=sum(m['baseline'] for m in members); pooled=sum(m['total'] for m in members)
 return {'pools':pools,'unmatched':unmatched,'metrics':{'requests':len(requests),'matched':len(served),'pools':len(pools),'baseline_spend':baseline,'pooled_spend':pooled,'student_savings':baseline-pooled,'baseline_trips':len(served),'pooled_trips':len(pools),'baseline_delivery_proxy':len(served)*individual_fee,'pooled_delivery_proxy':len(pools)*trip_cost,'restaurant_discount':sum(m['list_price']-m['food'] for m in members),'fee_rounding_surplus':sum(m['fee'] for m in members)-len(pools)*trip_cost}}
