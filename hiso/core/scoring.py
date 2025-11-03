def violates(m, c):
    return (m['K']>c['K_max'] or m['E']>c['E_max'] or m['M']>c['M_max'] or m['L']>c['L_max'] or m['C']>c['C_max'])

def score(m, w):
    return w['W_S']*m['S'] - w['W_L']*m['L'] - w['W_E']*m['E'] - w['W_M']*m['M'] - w['W_K']*m['K'] - w['W_C']*m['C']
