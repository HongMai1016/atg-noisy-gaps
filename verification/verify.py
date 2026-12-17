"""Numerical challenges and exact identities for the noisy-gap manuscript.
Python >= 3.11, no third-party packages. Does not certify the asymptotic proof.
"""
from decimal import Decimal as D, localcontext
from fractions import Fraction as F
from math import comb, log2
from itertools import combinations_with_replacement
from pathlib import Path
import csv

HERE = Path(__file__).resolve().parent
def check(test, msg):
    if not test:
        raise ArithmeticError(msg)

def dist(x,y):
    return max(abs(a-b) for a,b in zip(x,y,strict=True))

def moment(x,a):
    return sum(s**a for s in x)

def unit(x):
    n=moment(x,2).sqrt()
    return sorted(a/n for a in x)

def entropy(x):
    return -sum(t*t*(t*t).ln() for t in x)

def coef(x,u):
    # Direct product in coefficient order.
    c=[D(1)]
    for s in x:
        p=s**u
        c=[v-p*w for v,w in zip(c+[0],[0]+c)]
    return c

def gap(x,exponents,finite=False):
    # Compute via the local log-sum-exp price, width one.
    out=[]
    for a in exponents:
        W=D(1) if finite else 2/(2-a)
        lam=a*W
        g=D(len(x)).ln()-W*sum((lam*s.ln()/W).exp() for s in x).ln()
        check(abs((D(len(x)).ln()/W-g/W).exp()-moment(x,a))<D('1e-80'),"price identity")
        out.append(g)
    return out

def slopes(case, rows, labels, expected):
    last=rows[-1]
    prior=rows[-2]
    h0,x0=prior
    h,x=last
    out=[((t/v).ln()/(h/h0).ln()) for t,v in zip(x,x0)]
    for label,g,e in zip(labels,out,expected):
        check(abs(g-e)<D("0.00001"),(case,label,g,e))
    print(case, " | ".join(f"{k}={v:.6f}" for k,v in zip(labels,out)))

def test(prec):
    with localcontext() as ctx:
        ctx.prec=prec
        V=[D(-1),D(0),D(1)]
        U=[D(x)/7 for x in (-5,-3,8)]
        P=[D(2)/3,D(4)/3]
        data=[]
        for case in ('collision','boundary','grid'):
            rows=[]
            for k in (6,8,12,16,20,24,28,32,36,40):
                h=D(2)**(-k)
                if case=='collision':
                    x,y=[unit([1+h*d for d in v]) for v in (V,U)]
                    a=P
                    u=D(2)
                elif case=='boundary':
                    # a_1=1/2, a_2=3/2. sqrt(1)+sqrt(16)=sqrt(4)+sqrt(9).
                    x,y=[sorted([h*i for i in v]+[(1-h*h*sum(i*i for i in v)).sqrt()]) for v in ((1,16),(4,9))]
                    a=[D(1)/2,D(3)/2]
                    u=D(1)
                else:
                    x=[h*h,h,D(1)]
                    y=[h/2,h/2,D(1)]
                    a=[D(1),D(2)]
                    u=D(1)
                    xf,yf=list(map(F,x)),list(map(F,y))
                    t=F(h)
                    check(moment(xf,1)-moment(yf,1)==t*t and
                          moment(xf,2)-moment(yf,2)==t*t/2+t**4,"grid formula")
                e=dist(gap(x,a,case=='grid'),gap(y,a,case=='grid'))
                dx=dist(x,y)
                dc=dist(coef(x,u),coef(y,u))
                obs=[e,dx,dc]
                if case=='collision':
                    obs.append(abs(entropy(x)-entropy(y)))
                rows.append((h,obs))
                data.append([case,k]+[format(v,'.14E') for v in obs]+([''] if len(obs)==3 else []))
            labels=['gap','size','coefficient']
            if case=='collision':
                slopes(case,rows,labels+['entropy'],[3,1,3,3])
            else:
                slopes(case,rows,labels, [D('1.5'),1,1] if case=='boundary' else [2,1,2])
        return data

def grid_injection():
    for m in (1,2,3,4):
        pool=[F(0)]+[F(1,2**j) for j in range(9)]
        seen=[set() for _ in range(m)]
        count=0
        for x in combinations_with_replacement(pool,m):
            moments=tuple(moment(x,j) for j in range(1,m+1))
            count+=1
            for j in range(m):
                seen[j].add(moments[:j+1])
        idx=next(i+1 for i,A in enumerate(seen) if len(A)==count)
        print(f"grid q=1/2, m={m}, lists={count}, first separating prefix on finite test grid={idx}")
        check(idx==[1,2,2,2][m-1],"finite grid")
    # A+Bx+Cx^2 = (1-2x)(1-4x), mass 9 vs 6.
    check(all(1-6*t+8*t*t==0 for t in (F(1,2),F(1,4))),"polynomial")
    x,y=[F(1)]+[F(1,4)]*8, [F(1,2)]*6+[F(0)]*3
    check([moment(x,i)-moment(y,i) for i in (1,2,3)]==[0,0,F(3,8)],"m=9 threshold")
    print("m=9 exact tails tie on powers 1 and 2, third-power difference = 3/8.")

def type_checks():
    # x=(3/5,4/5), p=(9/25,16/25). Use only integer operations for N.
    H=-(9/25)*log2(9/25)-(16/25)*log2(16/25)
    print(f"p=(9/25,16/25), entropy bits={H:.10f}")
    for n in (25,100,400,1600,6400):
        k=9*n//25
        num,den=3**k*4**(n-k),5**n
        N=(2*den+num)//(2*num)
        check(2*abs(den-N*num)<=num,"integer multiplier")
        # Check the rescaling identity with a nonzero modular error.
        c=F(num,den)
        Z,G=F(5,8),8
        L=c-Z-G
        check(1==N*Z+N*G+N*L+(1-N*c) and (N*G)%8==0 and (8*N*Z).denominator==1,"rescale")
        d=comb(n,k)
        price=log2(d)/n
        check(H-log2(n+1)/n-1e-12<=price<=H+1e-12,"type")
        print(f"n={n}, log2(type size)/n={price:.10f}, log2(rounding bound) approx {log2(num)-log2(den)-1:.2f}")

if __name__=='__main__':
    a,b=test(135),test(180)
    check(a==b,"rounded output depends on precision")
    grid_injection()
    type_checks()
    with (HERE/"examples.csv").open('w',encoding='utf-8',newline='') as f:
        w=csv.writer(f,lineterminator='\n')
        w.writerow(['case','k_for_h=2^-k','gap_diff','size_diff','coefficient_diff','entropy_diff'])
        w.writerows(a)
    print("PASS: 30 scale tests at both precisions and exact grid and rescaling checks.")
