"""Certified inversion of two rounded complex-place gaps for r=3, w=1.
Only the Python 3 standard library is used. All sign tests are rational.
"""
from fractions import Fraction as Q
from math import isqrt

READINGS = (Q("0.05889152"), Q("0.11310009"))
TOL = Q("0.000000005")
DEN = 10**18

def require(ok, info):
    if not ok:
        raise ArithmeticError(info)

def exp_minus(t):
    """Alternating sums of degrees 23 and 24 bracket exp(-t), for 0<=t<=1."""
    require(0 <= t <= 1, "Taylor range")
    term = total = Q(1)
    for k in range(1,25):
        term *= -t/k
        total += term
    return total-term, total

def cube_bounds(a):
    low,high=0,4*DEN
    require(0 <= a < 64, "cube range")
    while high-low>1:
        mid=(high+low)//2
        if mid**3 * a.denominator <= a.numerator * DEN**3:
            low=mid
        else:
            high=mid
    return Q(low,DEN), Q(high,DEN)

def moment_bounds(g,eps,c,f):
    # M^3=c*exp(-f*g). The endpoint with larger gap gives the smaller power sum.
    low=c*exp_minus(f*(g+eps))[0]
    high=c*exp_minus(f*(g-eps))[1]
    return cube_bounds(low)[0], cube_bounds(high)[1]

def coefficients(readings,eps):
    a,b=moment_bounds(readings[0],eps,9,2)
    c,d=moment_bounds(readings[1],eps,3,1)
    # e1=M1, e2=(M1^2-M2)/2, e3=(1-e1*M2+e2*M1)/3
    l,h=(a*a-d)/2,(b*b-c)/2
    require(l>=0,"use general interval multiplication when e2 straddles zero")
    return (a,b), (l,h), ((1-b*d+l*a)/3,(1-a*c+h*b)/3)

def sign(v,coefs):
    (a,b),(l,h),(s,t)=coefs
    low=v**3 - b*v*v + l*v - t
    high=v**3 - a*v*v + h*v - s
    return 1 if low>0 else -1 if high<0 else 0

def brackets(coefs):
    # Opposite certified signs force a root of EVERY polynomial in the box.
    prev=None
    out=[]
    for j in range(257):
        v=Q(j,256)
        sv=sign(v,coefs)
        if sv==0:
            continue
        if prev and sv!=prev[1]:
            u,su=prev
            # Maintain the certified signs even if a midpoint is ambiguous.
            L,R=u,v
            for _ in range(48):
                p=(L+R)/2
                if sign(p,coefs)==su: L=p
                else: R=p
            a,b=L,v
            for _ in range(48):
                p=(a+b)/2
                if sign(p,coefs)==sv: b=p
                else: a=p
            require(sign(L,coefs)*sign(b,coefs)==-1,"bracket lost")
            out.append((L,b))
        prev=v,sv
    require(len(out)==3 and all(i[1]<j[0] for i,j in zip(out,out[1:])),
            "No certificate: three disjoint sign brackets were not found.")
    return out

def sizes(readings,eps):
    # y_i=x_i^(2/3); enclose x_i = sqrt(y_i^3).
    out=[]
    for u,v in brackets(coefficients(readings,eps)):
        low=isqrt((u**3 * DEN**2).__floor__())
        high=isqrt((v**3 * DEN**2).__floor__())+1
        out.append((Q(low,DEN),Q(high,DEN)))
    return out

def display(q,upper=False):
    a,r=divmod(q.numerator*10**10,q.denominator)
    a+=int(upper and r>0)
    return f"{a//10**10}.{a%10**10:010d}"

def witness_test(out):
    # Only used AFTER producing the bounds. No witness enters the inversion.
    y=[Q(i,6) for i in (3,4,5)]
    require(sum(v**3 for v in y)==1,"not normalized")
    for i,(g,c,f) in enumerate(zip(READINGS,(9,3),(2,1)),1):
        target=sum(v**i for v in y)**3
        require(c*exp_minus(f*(g+TOL))[1] < target < c*exp_minus(f*(g-TOL))[0],
                "input not consistent")
    for (a,b),v in zip(out,y):
        require(a*a<=v**3<=b*b,"witness excluded")

if __name__=="__main__":
    intervals=sizes(READINGS,TOL)
    print("g=(0.05889152, 0.11310009), epsilon=5e-9, lambda=(1,4), w=1")
    for i,(a,b) in enumerate(intervals,1):
        print(f"x_{i} in [{display(a)}, {display(b,True)}]")
    witness_test(intervals)
    print("PASS: disjoint rational sign certificates and a feasible witness.")
