from itertools import product
checks = 0
for phi, psi, chi in product(range(-12,13), repeat=3):
    for n in range(13):
        if max(n*phi-psi,chi)>=0:
            assert n*max(phi,chi)-min(psi,0)>=0
            checks+=1
print(checks, "exact integer premise transfers (diagnostic only)")
