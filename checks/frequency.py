"""Independent nonrecursive calculation, with comparison against the recursive version."""
from math import comb,isqrt
from pathlib import Path
import json
from functools import cache
from triples import optimum

if not __debug__:
    raise SystemExit('Run with assertions enabled')


def C(z):
    return z*(z-1)//2


@cache
def row(b,y,sign):
    # Solve y = b*j + sign*C(j) + u by binary search.
    lo,hi=0,b+1
    while lo+1<hi:
        i=(lo+hi)//2
        if b*i+sign*C(i)<=y:
            lo=i
        else:
            hi=i
    return lo,y-b*lo-sign*C(lo)


@cache
def G(b,y):
    i,u=row(b,y,1)
    return i*C(b)+C(i)*(2*b+i-1)+C(u)+i*u


@cache
def L(b,y):
    i,u=row(b,y,-1)
    return i*C(b)+C(i)*(b-i+1)+C(u)+2*i*u


def graph(b,y):
    i=(1+isqrt(8*y+1))//2
    u=y-C(i)
    return max(L(b,y),C(i)*(i-2)+C(u)+u*(i-1))


def once(b,d,y):
    best=graph(b,y)
    if b<3 or d<2:
        return best
    for s in range(max(2*b+1,(y+1)//2),min(y,b*d+C(d))+1):
        t=y-s
        j,_=row(b,s,1)
        if t>=C(b) or t>(j-1)*(b-1)+C(j-1):
            continue
        best=max(best,G(b,s)+2*t+max(G(b-1,t),L(b-1,t)))
    return best


def branch(n,m):
    k=n
    while comb(k,3)>m:
        k-=1
    size=comb(k,3)
    y=m-size
    return size*3*(k-3)//2+(k-2)*y+once(k-1,n-k,y)


def direct(n,m):
    V=comb(n,3)
    return max(branch(n,m),branch(n,V-m)+3*(n-3)*(2*m-V)//2)


@cache
def signed(n,k,m):
    if not m or k in (0,n):
        return 0
    values=[]
    for a in range(2):
        v=comb(n-1,k-a)
        if m<=v:
            values.append(signed(n-1,k-a,m))
        else:
            t=m-v
            values.append(signed(n-1,k-1+a,t)+(k if a else n-k)*t+
                          v*(k-a)*(n-1-k+a)//2)
    return max(values)


def compare():
    tests=misses=wins=0
    first=None
    for n in range(4,51):
        for m in range(1,comb(n,3)//2+1):
            a=direct(n,m)
            v=optimum(n,m)[0]
            tests+=1
            wins+=int(a>signed(n,3,m))
            if a!=v:
                misses+=1
                if first is None:
                    first=[n,m,a,v]
    return dict(tests=tests,misses=misses,first=first,wins=wins)


def absorption():
    tests=0
    for b in range(6,70):
        for j in range(2,min(b//3+1,12)):
            for t in range((b-1)*(j-1)+C(j-1)+1):
                for v in set([0,(b+j)//2,b+j-1]):
                    s=b*j+C(j)+v
                    gain=G(b,s+t)-G(b,s)-2*t-L(b+j-2,t)
                    assert 2*gain>=(j-2)*t,(b,j,v,t,gain)
                    tests+=1
    return tests


if __name__=='__main__':
    report=dict(comparison=compare(),absorption=absorption())
    out=Path(__file__).resolve().parents[1]/'evidence'/'frequency.json'
    if out.exists():
        assert json.loads(out.read_bytes())==report
    else:
        out.write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
    print(report)
