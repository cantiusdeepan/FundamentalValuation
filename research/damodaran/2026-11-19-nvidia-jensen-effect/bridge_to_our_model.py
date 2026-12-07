# Walk Aswath Damodaran's NVIDIA value (19 Nov 2026) to our NVDA tab, step by step.
# Credit: method and his inputs from "The Cost of Human Frailty: Nvidia's Jensen
# Huang Test!" (Musings on Markets), https://aswathdamodaran.blogspot.com/2026/11/the-cost-of-human-frailty-nvidias.html
# Our independent re-implementation, not his code.
def engine(p):
    rev0=p['rev0']; rf=p['rf']; gT=rf
    w1,wT=p['w1'],p['wT']
    # growth path
    gs=[p['g1']]+[p['g25']]*4+[p['g25']-(p['g25']-gT)*k/5 for k in range(1,6)]
    revs=[rev0]
    for g in gs: revs.append(revs[-1]*(1+g))
    rev11=revs[10]*(1+gT)
    allrev=revs+[rev11]
    tm,cy=p['tm'],p['cy']
    pv=0;df=1
    for t in range(1,11):
        if p['margin_style']=='dam':   # Y1 = m1 input, linear to target by cy
            m=p['m1'] if t==1 else (tm if t>=cy else tm+(p['m1']-tm)*(cy-t)/cy)
        else:                         # linear from base margin m0
            m=tm if t>=cy else tm-(tm-p['m0'])*(cy-t)/cy
        tx=p['te'] if t<=5 else p['te']+(p['tmg']-p['te'])*(t-5)/5
        nopat=allrev[t]*m*(1-tx)
        sc=p['sc1'] if t<=5 else p['sc2']
        if p['lag']: reinv=(allrev[t+1]-allrev[t])/sc
        else: reinv=(allrev[t]-allrev[t-1])/sc
        w=w1 if t<=5 else w1-(w1-wT)*(t-5)/5
        df/= (1+w); pv+=(nopat-reinv)*df
    fT=rev11*tm*(1-p['tmg'])*(1-gT/p['roic'])
    tv=fT/(wT-gT); op=pv+tv*df
    return (op+p['nonop'])/p['shares'], op
dam=dict(rev0=302.970,rf=0.0495,w1=0.0979,wT=0.09,g1=0.45,g25=0.20,tm=0.50,cy=5,margin_style='dam',m1=0.65,m0=None,
         te=0.175,tmg=0.25,sc1=1.2067,sc2=1.2067,lag=True,roic=0.12,
         nonop=56.586+51.157-484.8637-1.558,shares=24.315)
v,op=engine(dam); print("Damodaran replica: %.2f  op %.1f"%(v,op))
rep=dict(dam,g1=0.40,m1=0.60,sc1=1.21,sc2=1.21); print("Replacement CEO: %.2f"%engine(rep)[0])
ours_nonop=125.165-5
steps=[]
p=dict(dam); base=engine(p)[0]; steps.append(("Damodaran, Jensen as CEO (Q2 FY27 data)",base))
def step(label,**kw):
    global p
    p=dict(p,**kw); steps.append((label,engine(p)[0]))
step("Commitments not counted as debt (only $5bn expected guarantee loss)",nonop=56.586+51.157-38.351-1.558-5)
step("Q3 balance sheet: cash, all listed and private stakes, Anthropic placement",nonop=ours_nonop,shares=24.186)
step("Risk-free 4.74% and Q3 tax rate 16.5%",rf=0.0474,te=0.165)
step("Cost of capital 11.03% falling to 8.89% (his: 9.79% to 9.0%)",w1=0.1103,wT=0.0889)
step("Q3 trailing revenue and growth 70% then 6% (his: 45% then 20%)",rev0=361.808,g1=0.70,g25=0.06)
step("Margin from 66% to 55% (his: 65% to 50%)",margin_style='ours',m0=239.392/361.808,tm=0.55)
step("Sales-to-capital 2.0 then 2.5, no lag (his: 1.21 with R&D capitalised, one-year lag)",sc1=2.0,sc2=2.5,lag=False)
step("Return on capital after year 10: 20% (his: 12%)",roic=0.20)
prev=None
for l,v in steps:
    d="" if prev is None else "%+.2f"%(v-prev)
    print("%-95s %8.2f %s"%(l,v,d)); prev=v
print()
o=dict(p)
print("ours at his cost of capital 9.79/9.0: %.2f"%engine(dict(o,w1=0.0979,wT=0.09))[0])
print("ours with ROIC 12%%: %.2f, 15%%: %.2f"%(engine(dict(o,roic=0.12))[0],engine(dict(o,roic=0.15))[0]))
print("ours with margin 50%%: %.2f"%engine(dict(o,tm=0.50))[0])
print("ours with his growth 45/20 on Q3 base: %.2f"%engine(dict(o,g1=0.45,g25=0.20))[0])
print("ours with all core+partner commitments as debt (446.5 instead of 5): %.2f"%engine(dict(o,nonop=o['nonop']-441.5))[0])
