src = open('src/code_sampling.py').read()
old = '''    for c in SENSE_CODONS:
        p0 = pr[code[c]]
        for i, m in enumerate(NEIGHBORS[c]):
            a = code[m]
            if a == "*":
                continue
            d = pr[a] - p0
            w = ti if is_transition(c[i], m[i]) else tv'''
new = '''    for c in SENSE_CODONS:
        p0 = pr[code[c]]
        for m in NEIGHBORS[c]:
            a = code[m]
            if a == "*":
                continue
            pos = next(p for p in range(3) if c[p] != m[p])
            d = pr[a] - p0
            w = ti if is_transition(c[pos], m[pos]) else tv'''
assert old in src
open('src/code_sampling.py','w').write(src.replace(old, new))
print('fixed')
