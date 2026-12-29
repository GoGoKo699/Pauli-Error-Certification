#!/usr/bin/env python3
"""Check a marked trace, phase localization and both weight identities."""
import numpy as np
from scipy.integrate import quad

def density(y):
    a,b=(y-np.pi/2)/np.pi,(y+np.pi/2)/np.pi
    return (np.sinc(a)+np.sinc(b))**2/(2*np.pi)

print("packet probability",quad(density,-20,20)[0])
assert quad(density,-20,20)[0]>.99 and quad(density,40,80)[0]<.001
for n in [8,16,64]:
    p=1/n
    reject=1-abs(1+p*(np.exp(3.1j)-1))**2
    assert reject<=4*p*(1-p)+1e-12
    print(n,reject)
L=20.
for B in [0.,10.,500.]:
    w=lambda s,x: np.clip((2*L+B+s-x)/(4*L+2*B),0,1)
    for s in [0.,B/2,B]:
        for t in [.25,L/2]:
            x=np.linspace(-L,L+t,501)
            assert np.allclose(w(s,x-t)-w(s,x),t/(4*L+2*B))
            u=min(t,s)
            assert np.allclose(w(s-u,x-u),w(s,x))
