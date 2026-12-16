import numpy as np
def contrast(rho,kappa,rm=1000,km=450): return (1-kappa/km)/3+(rho-rm)/(2*rho+rm)
def acoustic(r,phi,f,E,eta,c=1480): return 2*(np.asarray(r)*1e-6)**2*(2*np.pi*f/c)*E*phi/(3*eta)*1e6
