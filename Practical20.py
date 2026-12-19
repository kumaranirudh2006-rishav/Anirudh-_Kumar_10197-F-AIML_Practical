p1_call=0.90
p2_call=0.70
p_alarm=0.001
p_nt_eq=0.998
p_nt_alarm=0.999

p_j=p1_call*p2_call*p_alarm*p_nt_alarm*p_nt_eq

print(p_j)
