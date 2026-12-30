import sys
from pathlib import Path
import random

sys.path.insert(0, str(Path(__file__).resolve().parent))
from positivity_guided_generator import generate_guided_tq
from it_abcd_battery import it_abcd_ok
from ladder_profile_translation_quivers import ladder_profile, reverse_tq
import time

def hunt(n_trials=1000, size=20):
    print(f"Starting OP counterexample hunt up to size {size}...")
    rng = random.Random(42)
    sym_count = 0
    for i in range(n_trials):
        # We try to push the cap_n to the size
        tq = generate_guided_tq(rng, cap_n=size, p_new_proj=0.2, p_stop=0.01)
        if not tq: continue
        # ensure it passes the IT ABCD battery
        if it_abcd_ok(tq):
            lp = ladder_profile(tq)
            lp_rev = ladder_profile(reverse_tq(tq))
            if lp != lp_rev:
                print(f"COUNTEREXAMPLE FOUND at size {tq['n']}!")
                print("TQ:", tq)
                print("LP:", lp)
                print("LP_REV:", lp_rev)
                return
            sym_count += 1
            if sym_count % 10 == 0:
                print(f"Verified {sym_count} valid IT quivers...")
    print(f"Tested {n_trials} trails, found {sym_count} valid IT quivers, all symmetric.")

if __name__ == '__main__':
    hunt(5000, 20)
