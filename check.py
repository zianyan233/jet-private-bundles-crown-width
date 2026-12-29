"""Finite adversarial checks, independent of Lean. Python 3.10+."""
from itertools import product, combinations
from math import comb

def sub(a,b):
    return (a & b) == a

def sarp(C):
    # Strict revealed comparisons over all bundles, not a menu privacy test.
    prev = [{a for a in range(len(C)) if a != b and
             any(c == b and sub(a,y) for y,c in enumerate(C))}
            for b in range(len(C))]
    for k in range(len(C)):
        for p in prev:
            if k in p:
                p.update(prev[k])
    return all(b not in p for b,p in enumerate(prev))

def iri(C):
    return all(C[z] == c for y,c in enumerate(C) for z in range(len(C))
               if sub(c,z) and sub(z,y))

def anti(n):
    for m in range(1,n+1):
        for f in combinations(range(n),m):
            if all(not sub(x,y) for x,y in combinations(f,2)):
                yield f

def failures(C,fs):
    return [f for f in fs if not any(all(C[x]==C[y] or not sub(C[x],y)
                                        for y in f) for x in f)]

def single(f,C):
    return all(sum(C[x]!=C[y] and sub(C[x],y) for x in f)==1 and
               sum(C[y]!=C[x] and sub(C[y],x) for x in f)==1 for y in f)

def small():
    fs = list(anti(8))
    total=ir=rat=one=0
    for C in product(*[[s for s in range(8) if sub(s,y)] for y in range(8)]):
        total += 1
        ok = sarp(C)
        rat += ok
        h = iri(C)
        ir += h
        bad = failures(C,fs)
        assert ok == (h and not bad)
        assert bool(bad) == any(single(f,C) for f in bad)
        if h and not ok and all((y^c).bit_count()<=1 for y,c in enumerate(C)):
            one += 1
            assert len(bad[0]) == 3
            for y in bad[0]:
                assert sarp(C[:y]+(y,)+C[y+1:])
    print('3 items: tables, IRI, rational, IRI single-rejection failures:',
          total,ir,rat,one)

def crown(d):
    # Reflected Gray order filtered by weight, independent of the paper recursion.
    k=d//2
    V=[x for j in range(1<<d) if (x:=j^(j>>1)).bit_count()==k]
    enc={ (1<<x)|(1<<y):i for i,(x,y) in enumerate(combinations(range(d),2)) }
    t=(comb(d,2)-1).bit_length()
    tags=[enc[x^y] for x,y in zip(V,V[1:]+V[:1])]
    low=[]
    for i,v in enumerate(V):
        old,new=tags[i-1],tags[i]
        assert old != new
        a=old|(old<<t)
        b=new|(new<<t)
        while True:
            low.append(v|sum(1<<(d+2*j+((a>>j)&1)) for j in range(2*t)))
            if a==b:
                break
            a^=(a^b)&-(a^b)
    L=len(low)
    inside=set(low)
    assert L==len(inside) and L>=comb(d,k)
    top=set()
    for x,y in zip(low,low[1:]+low[:1]):
        u=x|y
        assert u.bit_count()==k+2*t+1
        assert x.bit_count()==k+2*t
        assert {u^(1<<j) for j in range(d+4*t) if u>>j&1} & inside == {x,y}
        top.add(u)
    assert len(top)==L
    print('base, items, lower rank, crown rows:',d,d+4*t,k+2*t,L)

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    small()
    for d in range(3,14):
        crown(d)
