# Cartan runner configurations

Run the maintained entry point through the repository environment:

```text
uv run python tools/cartan_runner.py plan \
  experiments/cartan-determinant-counterexample/runner/configs/replay-v1.toml

runner_stamp=$(date +%Y%m%d-%H%M%S)
runner_dir=.research-scratch/cartan-determinant-counterexample/runner/replay-$runner_stamp

uv run python tools/cartan_runner.py replay \
  experiments/cartan-determinant-counterexample/runner/configs/replay-v1.toml \
  --run-dir "$runner_dir"
```

`benchmark-p2.toml` runs four same-profile pipelines sequentially.  Method 0
reruns the complete presentation cover; the Route-1 cases start from the
relation bounds already certified by that cover.  Thus their timing comparison
measures the downstream benefit of reusing certified bounds, while Route 1A,
1B, and 1C are literal same-input comparisons.

`frontier-d25-route1.toml` is a manual handoff configuration.  It only
characterizes the remaining P79/P67 numerical Betti projections and parks
survivors; it does not contain a complete presentation fallback and therefore
cannot produce a counterexample or close either profile by survival alone.
Its direct stage only rechecks the Claim-171 necessities and is expected to
survive; the substantive work is the attempted exact projection, capped at
100,000 points and one hour per profile.  Enumerated points are preserved under
the corresponding attempt work directory when enumeration exhausts or reaches
the cap.  A hard one-hour timeout loses the partial in-memory projection and a
retry restarts that case.  Planning it is safe:

```text
uv run python tools/cartan_runner.py plan \
  experiments/cartan-determinant-counterexample/runner/configs/frontier-d25-route1.toml
```

Launching it requires the owner's explicit frontier flag.  The development
work does not run this command:

```text
uv run python tools/cartan_runner.py run \
  experiments/cartan-determinant-counterexample/runner/configs/frontier-d25-route1.toml \
  --run-dir .research-scratch/cartan-determinant-counterexample/runner/d25-live \
  --allow-frontier
```

For a manual background launch, run this single command from the repository
root:

```text
./tools/run_cartan_frontier.sh
```

Inspect a live or completed run with another single command:

```text
./tools/run_cartan_frontier.sh --status
```

To validate the configuration without launching it:

```text
./tools/run_cartan_frontier.sh --plan
```
