"""Table of certificates: python3 summarize.py > certs_table.md"""
import json, glob, re, inputs, certify
chk = {}
for f in glob.glob('checker_*.txt'):
    for line in open(f):
        m = re.match(r'(certs/\S+)\s.*=> (PASS|FAIL)', line)
        if m: chk[m.group(1)] = m.group(2)
print('| # | d | a | B | status L4 | H | mode | box (n,x,l) | c | |U| | |V| | |s| | checker |')
print('|---|---|---|---|---|---|---|---|---|---|---|---|---|')
for i, (dn, an, Bn) in enumerate(inputs.ALL):
    st = 'undecided' if (dn, an, Bn) in inputs.UNDECIDED else 'heuristic'
    fn = 'certs/%s.json' % certify.tag(dn, an, Bn)
    try:
        c = json.load(open(fn))
        print('| %d | %s | %s | %s | %s | %s | %s | %s | %d | %d | %d | %d | %s |' % (i, dn, an, Bn, st, c['H'], c['mode'],
              c['box'], c['c'], c['sizes']['U'], c['sizes']['V'], c['sizes']['s'], chk.get(fn, 'pending')))
    except FileNotFoundError:
        print('| %d | %s | %s | %s | %s | - | - | - | - | - | - | - | none |' % (i, dn, an, Bn, st))
