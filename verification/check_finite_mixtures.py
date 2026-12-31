from math import comb, factorial
from fractions import Fraction
for r in range(1,6):
    h=2*r-1
    def gap(k):
        return sum((-1)**j*comb(h,j)*Fraction(j,h)**k for j in range(h+1))/2**(h-1)
    assert all(gap(k)==0 for k in range(h))
    assert abs(gap(h))==Fraction(factorial(h), h**h*2**(h-1))
print("Finite differences for one through five hidden settings passed")
