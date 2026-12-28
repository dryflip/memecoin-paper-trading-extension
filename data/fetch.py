import json,time,sys,urllib.request
from concurrent.futures import ThreadPoolExecutor
T0=time.time()
def rpc(url,m,p,to=8):
    try:
        r=urllib.request.Request(url,json.dumps({"jsonrpc":"2.0","id":1,"method":m,"params":p}).encode(),{'content-type':'application/json','user-agent':'Mozilla/5.0'})
        d=json.load(urllib.request.urlopen(r,timeout=to)); return d.get('result'), d.get('error')
    except Exception as e: return None,str(e)[:90]
A='https://api.mainnet-beta.solana.com'; B='https://solana-rpc.publicnode.com'
name,prog,n=sys.argv[1],sys.argv[2],int(sys.argv[3])
for u in (B,A):
    r,e=rpc(u,'getSignaturesForAddress',[prog,{"limit":900}],12)
    if r: break
    print(name,u[8:30],e)
sigs=[s['signature'] for s in r or [] if not s['err']]
def tx(s):
    for i in range(2):
        if time.time()-T0>38: return None
        t,e=rpc(B if i<2 else A,'getTransaction',[s,{"encoding":"jsonParsed","maxSupportedTransactionVersion":1,"commitment":"confirmed"}])
        if t: return (s,t)
        time.sleep(.6)
    return None
with ThreadPoolExecutor(4) as ex: out=[x for x in ex.map(tx,sigs[::max(1,len(sigs)//n)][:n]) if x]
json.dump(out,open(name+'_b.json','w')); print(name,'sigs',len(sigs),'tx',len(out),round(time.time()-T0))
