# Rational arithmetic diagnostic of the cutoff and pole inequalities.
from fractions import Fraction as F
from itertools import product
r = sorted({F(p,q) for q in range(1,13) for p in range(q+1)}, key=lambda a:(a.denominator,a))
eps = [min([F(1)]+[abs(x-y) for y in r[:j]])/2 for j,x in enumerate(r)]
def Y(j,t):
    return max(0, eps[j]/abs(t-r[j])-1)
z=0;bound=0
for i,j in product(range(len(r)),repeat=2):
    if i<j:
        assert Y(j,r[i])==0
        z+=1
tvals = [F(p,53) for p in range(1,53)] + [F(p,101) for p in range(1,101)]
for j,t in product(range(len(r)),tvals):
    for n in range(1,9):
        b=F(n*(n+1),r[j].denominator)/eps[j]
        K=-(-b.numerator//b.denominator)
        assert Y(j,t)+K*abs(r[j].denominator*t-r[j].numerator)>=n
        bound+=1
print(z, "cutoff checks;", bound, "pole-bound checks. Infinite rule validity is proved in PROOF.md.")
