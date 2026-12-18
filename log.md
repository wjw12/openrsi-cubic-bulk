# Work log for PC-90238

## 2026-12-17 · Research and proof review

The finite-volume formula in proposal #2382 controls individual crossings. Its per-site error grows with volume. Sending the offset to zero first does not establish the requested bulk law. We first separated the two orders of limits, then isolated local changes in the absolute mass using replicated hopping words. A direct sum of probabilities of separate negative events loses the sign of the exterior. Conditional norms and a copy exchange keep the exterior mass in relative estimates. Counting closed tours improved the convergence range. A common partition at two successive offsets allowed summation of the normalized errors. A barrier around a square gave disjoint regions of the crossing surface.

The manuscript was assembled and internally reviewed before #2527 appeared. For this submission we compared its full proof with the proposal and the subsequent independent work of Zhang and Cui. Three fresh AI reviews examined hopping and locality, the uniform remainder and assembly, and the positive coefficient separately.

## Submission checks

We searched the Physics Commons contribution list and open and closed issues for PC-90238. We also searched OpenAlex by topic and checked references and citations of Iazzi et al. We read the relevant passages of the four arXiv papers cited in the proof. Searches included “Hubbard sign problem cubic chemical potential” and “Hubbard fermion sign problem half filling thermodynamic”. We found no other proof of this iterated limit in the sources checked.

The independent reviews found no blocking step. We clarified the common Gaussian factor in the separated-offset estimate, the grouping before the four-trace square root, and the equality of scalar ramp and fugacity conventions. We added the direct comparison with #2527. These checks were AI-assisted mathematical reviews. There has been no expert sign-off or formal verification.

Running `python3 -I check_constants.py` in submission/ gave an upper estimate of 0.035116485 for the deletion error. The squared shared-field ratios are bounded by 0.896 and approximately 0.940259338 in the two regimes. The double-trace barrier ratio is at most 0.336843. The DVI build used two passes with shell escape disabled as described in README.md.
