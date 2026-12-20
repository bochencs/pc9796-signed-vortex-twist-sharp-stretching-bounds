"""Exact checks of finite identities in PC-9796, run with Python 3 and SymPy."""
import sympy as sy
from itertools import product
R=sy.Rational
def same(a,b):
    assert sy.simplify(sy.expand_log(a-b,force=True))==0,(a,b)
v,s,l,y,H=sy.symbols('v s l y H',positive=True)
K=3*v*sy.sqrt(1-v**2)
def ang(f): return sy.integrate(f,(v,0,1))
same(ang(K),1)
same(ang(K**2),R(6,5))
c=sy.integrate(3*s**2*ang(K)/(3*s),(s,0,l))
d=sy.integrate(3*s**2*ang(K**2)/(3*s)**2,(s,0,l))
same(c,l**2/2);same(d,2*l/5)
same((d-c**2)/c**2,8/(5*l**3)-1)
same(ang(K**2)*sy.integrate(s**-4,(s,l,sy.oo))/(4*sy.pi),1/(10*sy.pi*l**3))
same(ang(K**2)/3*sy.integrate(s,(s,0,l)),l**2/5)
print('Angular, radial, threshold, annular and kernel constants verified.')
a,b,p,t=sy.symbols('a b p t',positive=True)
m=sy.symbols('m',real=True)
D=sy.sqrt(m**2+b**2)
star=d*(1+m/D)/(2*c**2)
same(star*d-star**2*c**2,d**2*b**2/(4*c**2*D**2))
same(c*m+b*(d-2*star*c**2)/(2*(d*b/(2*c*D))),0)
same(c*m*star+b*d*b/(2*c*D),d*(m+D)/(2*c))
for M,B,L in product([-10,-1,0,1,10],[1,5],[R(1,8),R(4,5),1]):
    values={m:M,b:B,l:L}
    k=min(star.subs(values),1)
    f=p*c*m+b*sy.sqrt(p*d-p**2*c**2)
    j=f.subs(values)
    for n in range(21):
        assert sy.N(j.subs(p,k)-j.subs(p,R(n,20)),30)>=0
print('Positive-part optimizer and 630 objective comparisons verified.')
x,z=sy.symbols('x z',real=True)
w=(x*x+y*y+z*z)/a**2
U=sy.Matrix([-y,x,0])*sy.exp(-w)/2
curl=sy.Matrix([U[2].diff(y)-U[1].diff(z),U[0].diff(z)-U[2].diff(x),
                U[1].diff(x)-U[0].diff(y)])
h=(x*x+y*y)/a**2
same(curl.dot(curl)*sy.exp(2*w),1-2*h+h*w)
T=sy.Function('T')(x*x+y*y,z)
V=sy.Matrix([-y,x,0])*T
same(V[0].diff(x)+V[1].diff(y),0)
print('Central curl and divergence of arbitrary smooth azimuthal fields verified.')
M=sy.symbols('M',positive=True)
def cutmoment(q):
    return sy.integrate(3*s**2*(M/a**2)**q,(s,0,a))+sy.integrate(3*s**2*(M/s**2)**q,(s,a,1))
same(cutmoment(1),M*(3-2*a))
same(cutmoment(2),M**2*(4/a-3))
u=sy.symbols('u',real=True)
beta=R(3,8);w=(1-u**2)/2
triples=[(3-3*beta/(2*w),3*w/(2*beta)),(6*w/beta-3,3*w**2/beta**2),
         (3*w*(1+sy.log(w/beta)),3*w**2/beta)]
targets=[R(23,12)-R(9,16)*sy.log(3),R(124,45),sy.log(3)-R(1,20)]
for i,((A,C),target) in enumerate(zip(triples,targets)):
    g=sy.integrate(A,(u,0,R(1,2)))+sy.integrate(C,(u,R(1,2),1))
    same(g,target)
    print(['Mean','Second moment','Objective'][i],target,sy.N(target,16))
m,B,H=targets
assert B>4/((3-m)/2)-3
assert H<m/2+sy.sqrt(R(3,20)*(B-m**2))
print('Cap threshold and closed-form example checked.')
