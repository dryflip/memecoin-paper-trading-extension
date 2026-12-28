"""Compare DryFlip's fee formulas with the fees recorded by pump.fun itself.

Ground truth: the TradeEvent that the pump.fun program emits for each curve swap. It states the
SOL amount, the protocol fee and the creator fee, so no swap is selected or dropped by whether
the formula fits. Input: <terminal>_b.json files written by probe4.py.
"""
import json,collections,csv,itertools,time,struct
AL='123456789ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz'
def b58(s):
    n=0
    for c in s: n=n*58+AL.index(c)
    b=n.to_bytes((n.bit_length()+7)//8,'big'); return b'\0'*(len(s)-len(s.lstrip('1')))+b
TAG=bytes.fromhex('e445a52e51cb9a1d')+bytes.fromhex('bddb7fd34ee661ee')
def event(d):
    o=16+32; sol,tok=struct.unpack_from('<QQ',d,o); o+=16; buy=bool(d[o]); o+=1+32
    o+=8+32+32; bps,fee=struct.unpack_from('<QQ',d,o); o+=16+32; cb,cf=struct.unpack_from('<QQ',d,o)
    return dict(sol=sol,buy=buy,bps=bps,fee=fee,cb=cb,cf=cf)
def flat(t):
    for i in t['transaction']['message']['instructions']: yield i
    for g in t['meta'].get('innerInstructions') or []:
        for i in g['instructions']: yield i
rows=[]; tot=collections.Counter(); pct=collections.Counter()
for n in('axiom','terminal','photon','gmgn'):
    c=collections.Counter()
    for s,t in json.load(open(n+'_b.json')):
        c['sampled']+=1; ins=list(flat(t)); ev=[]
        for i in ins:
            if str(i.get('programId','')).startswith('6EF8') and i.get('data'):
                d=b58(i['data'])
                if d[:16]==TAG: ev.append(event(d))
        if not ev: c['no curve swap']+=1; continue
        if len(ev)>1 or any(str(i.get('programId','')).startswith('pAMMBay') for i in ins): c['several swaps in one transaction']+=1; continue
        e=ev[0]; S=e['sol']
        if S<10_000_000: c['under 0.01 SOL']+=1; continue
        c['examined']+=1; pct[(n,e['bps'],e['cb'])]+=1
        fee=e['fee']+e['cf']; side='buy' if e['buy'] else 'sell'
        # formula: 1.25% of the amount that reaches the curve (buy) or leaves it (sell)
        model=S*0.0125; ok=abs(model-fee)<=4; c['curve fee matches']+=ok
        if not ok: c['curve fee differs']+=1
        # terminal fee: 1% of the amount entered (buy, inside), of the pool amount (GMGN buy) or of the proceeds (sell)
        P=S+fee if e['buy'] else S-fee
        base=P/0.99 if (e['buy'] and n!='gmgn') else P; f=base*0.01
        tr=[int(i['parsed']['info']['lamports']) for i in ins if isinstance(i.get('parsed'),dict) and i['parsed'].get('type')=='transfer' and 'lamports' in i['parsed'].get('info',{})]
        delta=[b-a for a,b in zip(t['meta']['preBalances'],t['meta']['postBalances'])]
        vals=sorted(set(tr)|set(x for x in delta if x>300)); tol=max(5,f*3e-6)
        act=next((v for v in vals if abs(v-f)<=tol),None)
        if act is None: act=next((a+b for a,b in itertools.combinations(vals,2) if abs(a+b-f)<=tol),None)
        c['terminal fee exactly 1%']+=act is not None
        rows.append([time.strftime('%Y-%m-%dT%H:%M:%SZ',time.gmtime(t['blockTime'])),n,side,f'{S/1e9:.9f}',f'{model/1e9:.9f}',f'{fee/1e9:.9f}',e['bps'],e['cb'],f'{f/1e9:.9f}','' if act is None else f'{act/1e9:.9f}',s])
    print(n,dict(c)); tot.update(c)
print('TOTAL',dict(tot)); print(pct); rows.sort()
w=csv.writer(open('onchain-fee-check.csv','w')); w.writerow(['time_utc','terminal','side','curve_amount_sol','model_curve_fee_sol','actual_curve_fee_sol','protocol_fee_bps','creator_fee_bps','model_terminal_fee_sol','matching_terminal_fee_sol','signature']); w.writerows(rows)
print(len(rows),rows[0][0],rows[-1][0]); bad=[r for r in rows if abs(float(r[4])-float(r[5]))>4e-9]; print('curve misses',len(bad)); [print(r) for r in bad[:12]]
print('sides',collections.Counter((r[1],r[2]) for r in rows)); print('no 1%:',collections.Counter((r[1],r[2]) for r in rows if not r[9]))
