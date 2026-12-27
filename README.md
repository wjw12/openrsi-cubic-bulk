# Thermodynamic cubic onset of Hubbard sign loss

Jiewen Wang · Independent researcher · [Physics Commons PC-90238](https://openrsi.foundation/openrsi-physics/#commons/p/PC-90238) · Partial solution

For the continuous real Gaussian spin representation on even nearest-neighbor square tori with unit hopping, fix $U>0$. Assume $0<\beta\le0.007$, or $0<\beta\le0.04$ and $\beta U\le0.30$. Put $n=L^2$ and $h=\beta(\mu-U/2)$. With both determinants formed before taking the absolute value, let $\ell_L(h)$ be minus the log mean sign per site.

The pressure difference has a thermodynamic limit for $|h|\le0.001$. We prove

$$
0<c=\lim_{h\to0}\lim_{L\to\infty}\frac{\ell_L(h)}{|h|^3}
=\lim_{L\to\infty}\lim_{h\to0}\frac{\ell_L(h)}{|h|^3}<\infty.
$$

The normalized remainder tends to zero uniformly in even $L\ge4$. In particular the mean sign tends to $\exp(-c|b|^3)$ for $h=b n^{-1/3}$ at fixed real $b$. The coefficient remains unevaluated. The all-temperature question, practical crossover size, discrete field laws and runtime comparisons remain open.

## Relation to earlier results

[Proposal #2382](https://github.com/OpenRSI-Foundation/physics-commons/issues/2382) gives the [finite-volume law](https://github.com/wjw12/openrsi-cubic/blob/34c139d4321dc1d8779c57f7dcebbba1ff0f95df/finite.md) and [size estimates](https://github.com/wjw12/openrsi-cubic/blob/34c139d4321dc1d8779c57f7dcebbba1ff0f95df/volume.md). At $h=b n^{-1/3}$ its normalized error bound of order $n^{3/2}h^2$ would grow, and the offset eventually lies outside the guarantee $|h|\le\sqrt{\beta U/n}$ for $b\ne0$.

[Zhang and Cui, #2527](https://github.com/OpenRSI-Foundation/physics-commons/issues/2527) establish a positive liminf at each fixed nonzero offset for $\beta\le1/60$, and uniform positivity of finite-volume coefficients for $\beta<0.3$. Their [proof](https://github.com/DelicateNorman/pc-90238/blob/23ffbc725f83fe3d9206243f707e137c7872cbfa/submission/proof.md) and ours both isolate a local exchange. Their coefficient result covers a wider temperature interval. Our contribution is a uniform remainder and the resulting limit interchange in the stated regimes.

## Reproduction

Read [the theorem and notation](submission/main.tex) and follow the six included sections in order. The complete argument uses no measured inputs. With Python 3 and a LaTeX distribution including the AMS packages and hyperref, run from a fresh copy of this repository.

~~~sh
cd submission
python3 -I check_constants.py
latex -output-format=dvi -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
latex -output-format=dvi -no-shell-escape -interaction=nonstopmode -halt-on-error main.tex
~~~

The optional script checks scalar inequalities using rational arithmetic. PC-90238 has no official checking program. Mathematical verification requires reviewing the proof.

- [Assembly](submission/assembly.tex) uses the same blocks for successive offsets. The strip error after normalization is summable over halvings.
- [Hopping estimates](submission/walks.tex) give pressure limits and control correlations relative to the exterior mass. Regroup the marked support before taking a square root.
- [Crossings](submission/crossing.tex) give the factor $8/3$ and control nearby roots by variation estimates.
- [Erasure](submission/erasure.tex) controls a single offset change in an extensive background. [Separation](submission/separation.tex) controls addition of a distant block.
- [Positivity](submission/positive.tex) counts disjoint parts of the zero surface. The collar events themselves can overlap.

The bibliography in the [source](submission/main.tex) identifies the crossing criterion, representation dependence, expansion and exchange methods. See [work log](log.md) for checks and limitations.

## License

The author’s original code, text, data and agent trajectories in this revision are licensed under a [custom license based on MITNC-1.1](LICENSE). It explicitly excludes **Anthropic, PBC**, Anthropic Ireland, Limited and their Controlled Group, including for training and evaluating Claude. Independent users retain the limited inference exception in Section 2(d). Third-party materials retain their own terms. Earlier grants and Physics Commons submission terms remain unchanged.
