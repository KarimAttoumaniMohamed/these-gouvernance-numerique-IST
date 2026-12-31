"""Verifications ajoutees apres soutenance (sections 5.2.4, 6.1.6, 6.2.3, 6.3.9, Tableau 3.I).
A placer dans simulation/ a cote de analyses_ch6.py. Graine 2026."""
import sys, dataclasses, numpy as np, itertools, math
from analyses_ch6 import run,BASE,SC4,NAMES
# reimplementation independante
def sim(I,S,T,A,X,pi,nu,M,n):
    G=[];tr=[]
    for t in range(n):
        a=A(t);x=X(t)
        R=.40*a*I*(1-S)+.35*(1-T)*x+.25*a*x
        G.append(.35*I**1.15+.35*S**1.55+.30*T**1.35-.5*R);tr.append((I,S,T,R))
        Sn=min(1,max(0,S-.12*a+.06*nu))
        In=min(1,max(0,I+.08*T+.05*pi-.10*max(0,.40-S)))
        T=min(1,max(0,T*math.exp(-7*max(0,R-.62))+.09*Sn+.07*M-.08*x)); I,S=In,Sn
    return np.array(G),np.array(tr)
for k,sc in enumerate(SC4):
    A=lambda t:sc.A_profile[min(t,len(sc.A_profile)-1)];X=lambda t:sc.X_profile[min(t,len(sc.X_profile)-1)]
    g,tr=sim(sc.I0,sc.S0,sc.T0,A,X,sc.pi_active,sc.inv_S_active,sc.M_active,20)
    r=run(sc,BASE,20); print('SC',k+1,'ecart max',abs(g-r).max(),'Gfin',round(r[-1],4),'Amean',np.mean([A(t) for t in range(20)]),'Gmoy',r.mean().round(3))
g3=run(SC4[2],BASE,20);g4=run(SC4[3],BASE,20)
print('psi* final',(g3[-1]-g4[-1])/.2,'cumul',(g3-g4).mean()/.2)
# scenario 3 avec A=0,5, tout le reste egal
sc=dataclasses.replace(SC4[2],A_profile=[.5]*20); g=run(sc,BASE,20); print('SC3 A=.5 ->',g[-1], 'psi',(g3[-1]-g[-1])/.2,'moy',(g3-g).mean()/.2)
# invariance de K : pire cas
rng=np.random.default_rng(2026);N=100000
def inv(A,X,pi,nu,M,n=500):
    I=rng.uniform(.4,1,N);S=rng.uniform(.45,1,N);T=rng.uniform(.5,1,N);out=np.zeros(N,bool);Rm=0
    A=A(N);X=X(N)
    for _ in range(n):
        R=.40*A*I*(1-S)+.35*(1-T)*X+.25*A*X;Rm=max(Rm,R.max())
        Sn=np.clip(S-.12*A+.06*nu,0,1);I=np.clip(I+.08*T+.05*pi-.1*np.maximum(0,.4-S),0,1)
        T=np.clip(T*np.exp(-7*np.maximum(0,R-.62))+.09*Sn+.07*M-.08*X,0,1);S=Sn
        out|=(I<.4-1e-9)|(S<.45-1e-9)|(T<.5-1e-9)
    return out.sum(),Rm
u=lambda a,b:(lambda n:rng.uniform(a,b,n))
print('conditions OK, pi=0:',inv(u(0,.5),u(0,1),0,1,1))
print('sans invest:',inv(u(0.01,.5),u(0,1),0,0,1))
print('A>.5:',inv(u(.51,1),u(0,1),0,1,1))
print('sans audit X>.6:',inv(u(0,.5),u(.6,1),0,1,0))
print('A=.5 sans audit X<=.5',inv(u(0,.5),u(0,.5),0,1,0))
# jacobienne
J=np.array([[1,0,.08],[0,1,0],[0,.09,1]]);print(np.linalg.matrix_power(J,10),np.linalg.eigvals(J))
# transaction
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import dti as _d
DT={'A':_d.dti([.5,.75,.25,.5,.25],[.75,.75,.5,.75,.5,1.],_d.P_com)['DTI'],'B':_d.dti([.75,.75,.5,.75,.75],[.25,0,.25,0,.25,0],_d.P_com)['DTI'],'Com':_d.dti(_d.S_com,_d.R_com,_d.P_com)['DTI']}
for n,d in DT.items():
    tau=(1+d)/2;f=tau**-1.4;c=.5+.8*f;print(n,tau,f,c,c/1.3,'part risque',.8*f/c)
fa=((1+DT['A'])/2)**-1.4;fb=((1+DT['B'])/2)**-1.4
for r in (.2,.4,.615,.8): print(r,(1-r+r*fa),(1-r+r*fb),(1-r+r*fa)/(1-r+r*fb))
# distances
V=['OI','E','SP','SC','CT','UF'];W={('E','SP'):.8,('E','SC'):.6,('E','CT'):.5,('CT','UF'):.9,('CT','E'):.4,('SP','UF'):.7,('SP','E'):.6,('OI','E'):.5,('OI','SC'):.4,('SC','CT'):.4,('SC','E'):.3}
P={(a,b):(1. if a==b else W.get((a,b),0.)) for a in V for b in V}
for k in V:
    for a in V:
        for b in V: P[a,b]=max(P[a,b],P[a,k]*P[k,b])
for a in V: print(a,[f"{W.get((a,b),0):.1f}/{-math.log(P[a,b]):.2f}/{P[a,b]:.3f}" if P[a,b]>0 else 'inf' for b in V])
print(all(abs(P[e]-w)<1e-12 for e,w in W.items()))
