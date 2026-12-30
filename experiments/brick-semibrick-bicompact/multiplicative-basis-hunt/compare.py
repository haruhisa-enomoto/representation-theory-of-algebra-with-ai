"""python compare.py FILE_A FILE_B   Compare the outcomes of two scans of the same algebras
(for instance over two coefficient fields), matched by quiver, paths and identifications."""
import sys, json, collections


def load(fn):
    out = {}
    for l in open(fn):
        r = json.loads(l)
        if 'status' not in r:
            continue
        key = json.dumps([r['arrows'], r['paths'], r.get('merged', [])])
        out[key] = r
    return out


a, b = load(sys.argv[1]), load(sys.argv[2])
common = sorted(set(a) & set(b))
print('algebras in A, B, common:', len(a), len(b), len(common))
c = collections.Counter()
diff = []
for k in common:
    ra, rb = a[k], b[k]
    sa = (ra['status'], ra.get('chambers') if ra['status'] == 'finite' else tuple(ra.get('witness', [])))
    sb = (rb['status'], rb.get('chambers') if rb['status'] == 'finite' else tuple(rb.get('witness', [])))
    c[(ra['status'], rb['status'])] += 1
    if sa != sb:
        diff.append((k, sa, sb))
print('status pairs:', dict(c))
print('algebras whose status, chamber count or first witness differ:', len(diff))
for k, sa, sb in diff[:20]:
    print('  ', k, sa, sb)
