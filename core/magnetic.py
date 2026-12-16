import numpy as np
MU=4*np.pi*1e-7
def magnetic(r,chi,g,eta): return chi*(np.asarray(r)*1e-6)**2*g/(9*MU*eta)*1e6
