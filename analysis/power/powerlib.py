import numpy as np
rng=np.random.default_rng(2)
def sim(C,v,K,p_en,p_ar,rho=0.6,sd_c=1.2,sd_i=0.6,nsim=800,m=1):
    # m = number of models pooled (model effect random, analysed by averaging)
    hits=0
    le=np.log(p_en/(1-p_en)); la=np.log(p_ar/(1-p_ar))
    for _ in range(nsim):
        d_all=np.zeros(C)
        for _m in range(m):
            a=rng.standard_normal(C); b=rho*a+np.sqrt(1-rho**2)*rng.standard_normal(C)
            ie=rng.standard_normal((C,v))*sd_i; ia=rng.standard_normal((C,v))*sd_i
            pe=1/(1+np.exp(-(sd_c*a[:,None]+ie+le))); pa=1/(1+np.exp(-(sd_c*b[:,None]+ia+la)))
            xe=rng.binomial(K,pe)/K; xa=rng.binomial(K,pa)/K
            d_all+= (xa-xe).mean(axis=1)/m
        t=d_all.mean()/(d_all.std(ddof=1)/np.sqrt(C))
        if abs(t)>1.96: hits+=1
    return hits/nsim
