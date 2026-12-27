"""Kalman filter, local-level model: y_t=mu_t+e_t, mu_t=mu_{t-1}+eta_t. Filtered states + loglik."""
import math
def kalman_local_level(y,sigma_e=1.0,sigma_eta=0.5):
    mu=y[0]; P=10.0; filtered=[]; ll=0.0
    for obs in y:
        P_pred=P+sigma_eta**2; F=P_pred+sigma_e**2; innov=obs-mu; K=P_pred/F
        mu=mu+K*innov; P=(1-K)*P_pred; filtered.append(mu)
        ll+=-0.5*(math.log(2*math.pi*F)+innov*innov/F)
    return {"filtered":filtered,"loglik":ll,"final_state":mu}
