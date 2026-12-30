"""Integer recurrence for triples. The optional reconstruction returns actual families."""
from functools import cache
from itertools import combinations
from math import comb,isqrt


def C(x):
    return x*(x-1)//2


def clique_parameters(y):
    x=(1+isqrt(1+8*y))//2
    return x,y-C(x)


def complete_score(y):
    x,r=clique_parameters(y)
    return C(x)*(x-2)+r*(x-1)+C(r)


def star_score(n,y):
    # Vertex complementation in J(n,2).
    return complete_score(C(n)-y)+(n-2)*(2*y-C(n))


def graph(n,y):
    assert 0<=y<=C(n)
    return max(complete_score(y),star_score(n,y))


def H(b,j):
    return b*j+C(j)


def group(b,s):
    j,r=clique_parameters(C(b)+s)
    return j-b,r


def G(b,s):
    return complete_score(C(b)+s)-C(b)*(b-2)-(b-1)*s


@cache
def exterior(b,d,y):
    assert b>=2 and d>=1 and 0<=y<C(b+1)
    best=graph(b+1,y)
    split=None
    if b>=3 and y>=b:
        for t in range(max(0,y-H(b,d)),min((y-1)//2,C(b)-1,y-b)+1):
            s=y-t
            j,_=group(b,s)
            if t>H(b-1,j):
                continue
            val=G(b,s)+2*t+exterior(b-1,j,t)[0]
            if val>best:
                best=val
                split=(s,j,t)
    return best,split


def at_size(n,m):
    k=3
    while k<n and comb(k+1,3)<=m:
        k+=1
    N=comb(k,3)
    y=m-N
    b=k-1
    E=3*(k-3)*N//2+(b-1)*y
    return (E+(exterior(b,n-k,y)[0] if y else 0),b,y)


def optimum(n,m):
    V=comb(n,3)
    assert 0<=m<=V
    if m==0 or m==V:
        return (3*(n-3)*m//2,False)
    u=at_size(n,m)[0]
    v=at_size(n,V-m)[0]+3*(n-3)*(2*m-V)//2
    return max(u,v),v>u


def subsets(S,k):
    return {frozenset(x) for x in combinations(S,k)}


def clique_pairs(vertices,y):
    n,r=clique_parameters(y)
    edges=subsets(vertices[:n],2)
    if r:
        edges|={frozenset((vertices[n],a)) for a in vertices[:r]}
    return edges


def construct(A,D,y):
    b=len(A)-1
    if not y:
        return subsets(A,3)
    choice=exterior(b,len(D),y)[1]
    if choice is None:
        if complete_score(y)>=star_score(b+1,y):
            pairs=clique_pairs(A,y)
        else:
            pairs=subsets(A,2)-clique_pairs(A,C(b+1)-y)
        return subsets(A,3)|{p|{D[0]} for p in pairs}
    s,j,t=choice
    pairs=clique_pairs(A[1:]+D,C(b)+s)
    return {p|{A[0]} for p in pairs}|construct(A[1:],D[:j],t)


def witness(n,m):
    V=comb(n,3)
    if m==0:
        return set()
    flip=optimum(n,m)[1]
    score,b,y=at_size(n,V-m if flip else m)
    words=construct(list(range(b+1)),list(range(b+1,n)),y)
    return subsets(range(n),3)-words if flip else words


def signed(n,m):
    @cache
    def dp(n,r,m):
        if not m or r==0 or n==r:
            return 0
        scores=[]
        for a in (0,1):
            size=comb(n-1,r-a)
            if m<=size:
                scores.append(dp(n-1,r-a,m))
            else:
                scores.append(size*(r-a)*(n-1-r+a)//2+(m-size)*(r if a else n-r)+
                              dp(n-1,r-1+a,m-size))
        return max(scores)
    return dp(n,3,m)
