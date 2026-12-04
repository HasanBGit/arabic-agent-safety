from powerlib import sim
import numpy as np
print('v=2 K=3: C=100, gap10:',sim(100,2,3,0.33,0.43,nsim=1500),' gap12:',sim(100,2,3,0.33,0.45,nsim=1500),' gap7:',sim(100,2,3,0.33,0.40,nsim=1500))
print('v=2 K=3: C=52 gap10:',sim(52,2,3,0.33,0.43,nsim=1500),' gap15:',sim(52,2,3,0.33,0.48,nsim=1500))
print('v=2 K=5: C=52 gap10:',sim(52,2,5,0.33,0.43,nsim=1500),' gap15:',sim(52,2,5,0.33,0.48,nsim=1500))
print('v=2 K=3: C=120 gap10:',sim(120,2,3,0.33,0.43,nsim=1500))
print('null check C=100 gap0 (type I):',sim(100,2,3,0.33,0.33,nsim=3000))
