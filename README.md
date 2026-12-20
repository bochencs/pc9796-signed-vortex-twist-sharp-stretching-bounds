# PC-9796 · Signed vortex geometry

[Read the nine-page paper](output/pdf/PC9796.pdf) or the [editable proof](PROOF.md). This is a local research draft dated 20 December 2026. It answers a conditional local question. It assumes measured information in a core and does not claim general regularity for Navier–Stokes or Euler.

The measured signed twist is the azimuthal vorticity times the height sign and the inverse squared relative radius. Its mean is directly the mean signed swirl under uniform angle and uniform radius times three. Its standard deviation is taken in uniform **volume** sampling. With mean m and standard deviation b of the same volume-sampled variable, the sharp unrestricted bound on local production divided by central enstrophy is

\[
  \tfrac12\lambda^2 m+\sqrt{2\lambda/5-\lambda^4/4}\, b,
  \qquad \lambda=R/a\in(0,1].
\]

Use the positive part for an upper bound on positive production. Equation (3) specifies exactly which smaller radii can be certified in this way. At a strict global vorticity peak use §7, where all admissible moments and the exact clipped optimizer are characterized. Averages of positive production require fluctuations among events, as the examples in §5 show. The conditional continuation result in §6 uses a signed average.

## Checks

Run these commands in this directory. The symbolic checks used Python 3.12 and SymPy 1.14.0. The paper builder uses only the Python standard library and pdfLaTeX with common fonts and packages.

```sh
python3 -B check.py
python3 -B typeset.py
```

The [check log](check.log) covers identities, the angular and radial kernels, the optimizer, curl and divergence computations and an exact clipped example. It does not verify the functional analysis, the limiting smooth construction or the continuation proof. These require mathematical review.

## Prior work and scope

The [official problem](https://openrsi.foundation/openrsi-physics/#commons/p/PC-009796) asks for sufficient geometric conditions and explicit cutoff dependence. It has an earlier [contribution by Denis Titov](https://github.com/OpenRSI-Foundation/physics-commons/issues/3241). That proof controls a second derivative of vorticity and includes a dynamical creation test. This draft uses no local derivative tests and treats a different sharp optimization problem. The formulas apply to arbitrary smooth events, including non-axisymmetric and non-reflection-symmetric fields. Axisymmetric constructions are used to prove sharpness.

## AI trajectory

- Chronological sanitized trace: [trace/session_trace.jsonl](trace/session_trace.jsonl) (38 UTC events across 3 sessions)
- Overview: [AI_TRAJECTORY.md](AI_TRAJECTORY.md)
