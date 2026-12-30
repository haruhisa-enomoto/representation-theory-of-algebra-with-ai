import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from ladder_profile_translation_quivers import reverse_tq, ladder_profile
from it_abcd_battery import it_abcd_ok

def verify():
    cert_path = REPO_ROOT / "data" / "op-invariance" / "counterexample_tq_size10_20260713.json"
    with open(cert_path, 'r') as f:
        data = json.load(f)

    for idx, tq in enumerate(data["counterexamples"]):
        # Fix json string keys for tau back to int
        tq["tau"] = {int(k): int(v) for k, v in tq["tau"].items()}
        tq["arrows"] = [tuple(a) for a in tq["arrows"]]

        ok, reason = it_abcd_ok(tq)
        if not ok:
            print(f"Counterexample {idx+1} failed IT ABCD check: {reason}")
            sys.exit(1)

        lp, nt = ladder_profile(tq)
        lp_rev, nt2 = ladder_profile(reverse_tq(tq))

        if lp == lp_rev:
            print(f"Counterexample {idx+1} has SYMMETRIC profiles! Verification failed.")
            sys.exit(1)

        print(f"Counterexample {idx+1} successfully verified.")
        print(f"Profile: {lp}")
        print(f"Reverse: {lp_rev}")

    print("\nAll counterexamples verified successfully.")

if __name__ == "__main__":
    verify()
