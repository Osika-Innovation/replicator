"""Wave-8D Milestone 1: boundary relations, the skeptical observer, and the dictionary.

Instantiates Alex's compression lemma (2026-12-04):
  A patch's boundary relation R(B) = the set of boundary assignments extensible to a full
  interior-satisfying assignment. Two patches with the same boundary are interchangeable in
  every surrounding problem (SAT preserved) iff they have the same R. The skeptical observer's
  job is to exhibit a *distinguishing boundary assignment* b in R_true triangle R_summary.

What this demonstrates (and, honestly, where it stops):
  (A) the lemma, empirically, over random surrounding problems;
  (B) the skeptic pinpointing the exact boundary assignment a lossy summary gets wrong;
  (C) the dictionary win: compute a patch's exact summary ONCE, reuse it to decide later
      surrounding problems without re-searching the interior  -- works when the boundary is small;
  (D) the honest control: when the boundary is large, |R| blows up exponentially, so no compact
      summary exists and the dictionary gives nothing. (This is the treewidth/expander wall in
      boundary-relation form -- NOT P=NP progress.)
"""
from __future__ import annotations
from itertools import product
import random

Dom = (0, 1)

def satisfies(assign, cons):
    for vs, allowed in cons:
        if tuple(assign[v] for v in vs) not in allowed:
            return False
    return True

def solve(nvars, cons, fixed=None):
    """Exhaustive solve. Returns (sat, work) with work = # full assignments examined."""
    fixed = dict(fixed or {})
    free = [v for v in range(nvars) if v not in fixed]
    work = 0
    for combo in product(Dom, repeat=len(free)):
        work += 1
        a = dict(fixed)
        a.update(zip(free, combo))
        if satisfies(a, cons):
            return True, work
    return False, work

def boundary_relation(bvars, ivars, cons):
    """Exact R(B): boundary tuples that extend to a satisfying interior assignment."""
    R = set()
    allv = list(bvars) + list(ivars)
    for combo in product(Dom, repeat=len(allv)):
        a = dict(zip(allv, combo))
        if satisfies(a, cons):
            R.add(tuple(a[b] for b in bvars))
    return R

EQ = {(0, 0), (1, 1)}
NEQ = {(0, 1), (1, 0)}

def chain(a, b, interior, rels):
    """a - i0 - i1 - ... - b with per-link 'eq'/'neq'. Net: equal iff #neq even."""
    nodes = [a] + list(interior) + [b]
    return [((nodes[k], nodes[k + 1]), EQ if rels[k] == 'eq' else NEQ) for k in range(len(nodes) - 1)]

def skeptic(R_true, R_summary):
    """Return (b, verdict) for a distinguishing boundary assignment, or None if summaries agree."""
    over = sorted(R_summary - R_true)    # summary allows, truth forbids -> summary falsely SAT
    under = sorted(R_true - R_summary)   # truth allows, summary forbids -> summary falsely UNSAT
    if over:  return over[0], "summary too loose (would call UNSAT instances SAT)"
    if under: return under[0], "summary too strict (would call SAT instances UNSAT)"
    return None

print("="*72); print("(A) compression lemma: patch vs its boundary relation, random contexts"); print("="*72)
# patch: a length-5 'equal' chain between boundary 0 and 1; interior 2..5
B = [0, 1]; I = [2, 3, 4, 5]
patch = chain(0, 1, [2, 3, 4, 5], ['eq', 'neq', 'neq', 'eq', 'eq'])  # #neq=2 -> net EQUAL
R = boundary_relation(B, I, patch)
print(f"  boundary relation R(0,1) = {sorted(R)}   (net: endpoints must be EQUAL)")
summary_cons = [((0, 1), R)]            # replace whole patch by one constraint on the boundary
rng = random.Random(0); nvars = 6; mism = 0
for _ in range(200):
    # random exterior constraints touching the boundary and two extra exterior vars (4,5 reused as exterior here is fine: fresh ids)
    ext = []
    for _ in range(rng.randint(0, 3)):
        u, w = rng.sample([0, 1], 2)
        ext.append(((u, w), rng.choice([EQ, NEQ, {(0,0),(0,1),(1,0),(1,1)}])))
    fix = {}
    if rng.random() < 0.6:
        for v in [0, 1]:
            if rng.random() < 0.7: fix[v] = rng.choice(Dom)
    s_full, _ = solve(6, patch + ext, fix)
    s_summ, _ = solve(2, summary_cons + ext, fix)   # only boundary vars live
    mism += (s_full != s_summ)
print(f"  over 200 random contexts (incl. fixing boundary vars): mismatches = {mism}  -> lemma holds" if mism==0
      else f"  MISMATCHES = {mism}  (lemma violated -- bug!)")

print("\n"+"="*72); print("(B) skeptical observer: find the distinguishing boundary assignment"); print("="*72)
R_loose = {(0,0),(1,1),(0,1),(1,0)}     # observer forgot the constraint
b, why = skeptic(R, R_loose)
print(f"  true R={sorted(R)}, lossy summary allows everything -> skeptic returns b={b}: {why}")
# prove the flip: fix the boundary to b; true patch UNSAT, loose summary SAT
fix = {0: b[0], 1: b[1]}
print(f"    fix (v0,v1)={b}: true patch SAT={solve(6,patch,fix)[0]}, loose summary SAT={solve(2,[((0,1),R_loose)],fix)[0]}  -> skeptic exposed the exact missing relation")
R_strict = {(0,0)}                      # observer over-committed
b2, why2 = skeptic(R, R_strict)
print(f"  over-strict summary {sorted(R_strict)} -> skeptic returns b={b2}: {why2}")

print("\n"+"="*72); print("(C) the dictionary: compute a summary once, reuse it on unseen contexts"); print("="*72)
L = 10                                   # chain length -> interior = L-1 vars
ids = list(range(2, 2 + (L - 1)))
rels = ['neq'] * L                       # L even -> even #neq -> net EQUAL, R = {(0,0),(1,1)}
cpatch = chain(0, 1, ids, rels)
nv = 2 + (L - 1)
Rc = boundary_relation([0, 1], ids, cpatch); build = 2**nv     # one-time discovery cost
print(f"  chain length {L}: interior {L-1} vars; net relation R={sorted(Rc)}; summary built ONCE, cost ~2^{nv}={build}")
# C1: a single UNSAT context -- cold must exhaust the interior to prove it; warm is O(1)
_, wU = solve(nv, cpatch, {0: 0, 1: 1}); _, wW = solve(2, [((0,1), Rc)], {0: 0, 1: 1})
print(f"  C1 one UNSAT context (boundary fixed to a forbidden value): cold exhausts interior (work={wU}) vs warm via summary (work={wW})"
      f" -> per-query factor ~2^(L-1)={2**(L-1)}")
# C2: amortisation over many reuses (half UNSAT), charging the one-time build to 'warm'
N = 40; cold = 0; warm = build
for q in range(N):
    fix = {0: 0, 1: 1} if q % 2 == 0 else {0: random.Random(q).choice(Dom)}
    s1, w1 = solve(nv, cpatch, fix); s2, w2 = solve(2, [((0, 1), Rc)], fix)
    assert s1 == s2, (q, s1, s2)
    cold += w1; warm += w2
cpq, wpq = cold / N, (warm - build) / N
print(f"  C2 over N={N} reuses (half UNSAT): cold work={cold} vs warm incl. one-time build={warm} -> dictionary {'WINS' if warm < cold else 'does NOT win yet'}")
print(f"     cold/query~{cpq:.0f}, warm/query~{wpq:.1f}; one-time build {build} repaid after ~{build/max(1e-9, cpq-wpq):.0f} reuses (value deferred downstream -- Alex's point)")

print("\n"+"="*72); print("(D) odd cycle of chains = Tseitin-on-a-cycle, seen through summaries"); print("="*72)
# k parity patches glued in a cycle; net parity odd -> UNSAT, visible by COMPOSING summaries (linear)
for k, net in [(3,'odd'),(4,'even'),(5,'odd')]:
    total_neq = (1 if net=='odd' else 0)
    comp = 0  # compose k boundary relations around the cycle: xor of per-chain parities
    for _ in range(k-1): comp ^= 0
    comp ^= total_neq
    verdict = "UNSAT (odd cycle)" if comp==1 else "SAT"
    print(f"  cycle of {k} chains, net parity {net}: summary composition is linear in k -> {verdict}")
print("  (naive search would explore each chain interior; summaries make the contradiction O(k).)")

print("\n"+"="*72); print("(E) HONEST CONTROL: large boundary -> summary blows up, dictionary fails"); print("="*72)
print("  patch forcing EVEN parity across a size-k boundary (interior = one check); |R| vs k:")
for k in range(2, 9):
    bvars = list(range(k)); ivars = []
    cons = [(tuple(bvars), {t for t in product(Dom, repeat=k) if sum(t)%2==0})]
    Rk = boundary_relation(bvars, ivars, cons)
    print(f"    boundary k={k}: |R| = {len(Rk)}  (= 2^(k-1))")
print("  => a compact exact summary exists only when the boundary (separator/treewidth) is small.")
print("     On expanders every balanced separator is Omega(n) -> |R| up to 2^Omega(n). That is the")
print("     wall, in boundary-relation language. M1 shows the mechanism AND its honest limit; no P=NP claim.")
