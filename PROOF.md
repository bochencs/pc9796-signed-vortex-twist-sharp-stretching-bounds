# Signed vortex geometry from two measurements in a core

**A proposed solution of PC-9796.** A local diagnostic is requested under quantitative geometric hypotheses, for an arbitrary smooth unforced flow. We give a sharp answer when the measurements are a signed mean and a scatter in the core. We also give a sharp estimate for the mean of the positive part over many events. The latter requires fluctuation information that even a complete conditional mean field can miss. A continuation test follows for unforced Navier–Stokes. No assumption below is asserted to occur automatically in every solution.

## 1. One core and every cutoff

At a point with vorticity magnitude \(M>0\), orient the third axis along the central vorticity. Use the question's notation for cylindrical coordinates around the point. Let \(a>0\) be the core radius, and choose a displacement uniformly by volume in the ball of radius \(a\). Put
\[
 s=r/a,\qquad v=|z|/r,\qquad
 X=s^{-2}\operatorname{sgn}(z)\omega_\theta(x+\mathbf r),
 \qquad m=\mathbb E X,\quad b=\sqrt{\mathbb E(X-m)^2}.
\]
Values on the axis, equator and at the center are immaterial. The mean is equivalently three times the signed swirl averaged with uniform radius and uniform direction. The factor \(s^{-2}\) makes a quadratic opposing twist have a scale-independent size when sampled on smaller concentric spheres with \(a\) fixed. Even without any such quadratic law, smoothness gives \(\omega_\theta=O(r)\) because the central vector has no transverse component. Thus both measurements are finite. They use only the vorticity in the core. They keep the sign of the twist and forget the sites of the measured values. In particular they require neither polar binning nor measurements of the local strain or derivatives of the vorticity.

For \(0<R\le a\), set
\[
 \lambda=R/a,\qquad c=\lambda^2/2,\quad d=2\lambda/5,\quad
 h=\sqrt{d-c^2}.
\]
Then
\[
 \boxed{\quad M^{-2} P^L(x;R)\le c m+h b .\quad}                    \tag{1}
\]
Take positive parts on both sides. This single pair of measured numbers works for every cutoff, even one selected afterwards. For a given cutoff and \(b>0\) the right side is the **exact supremum** at fixed \(a,M,m,b\), even among smooth compactly supported solenoidal initial velocities for ordinary unforced Euler or Navier–Stokes on \(\mathbb R^3\). One need not have a single maximizer for different cutoffs. The same sharpness holds at a strict global vorticity maximum if \((|m|+b)/M\) is sufficiently small for the fixed cutoff. Section 4 proves these claims. Section 7 gives the sharp replacement under a peak constraint at *all* feasible moment sizes.

For example, local production at the full core scale is nonpositive if
\[
 m\le-\sqrt{3/5}\,b,
 \qquad\text{equivalently}\qquad
 m\le -\sqrt{3/8}\,(\mathbb E X^2)^{1/2}.                           \tag{2}
\]
Positive twist can occupy a substantial fraction of the volume. If \(m<0\), the precise region of guaranteed nonpositivity within the core is
\[
                      \lambda^3\ge\frac85\frac{b^2}{b^2+m^2}.       \tag{3}
\]
A small inner ball can still have the wrong sign. For a test at all smaller radii, one can check (2) on nested balls or use the shell test in §3.

For \(R>a\), add to (1) at \(\lambda=1\) the allowance
\[
                  \int_a^R B(r)\,\frac{dr}{r},                     \tag{4}
\]
where \(B(r)\) bounds the positive signed swirl on the sphere of radius \(r\). For constant \(B\) this is \(B\log(R/a)\). A negative margin in (1) offsets the annulus before taking the positive part. Thus (1) also supplies a bound for an opposing core with a surrounding amplifying twist.

**Proof.** With uniform volume sampling, \(s,v\) are independent with densities \(3s^2\) and \(1\) on \((0,1)\). Define
\[
 K(v)=3v\sqrt{1-v^2},\qquad W=\mathbf1_{s\le\lambda}\frac{K(v)}{3s}.
\]
The question's Biot–Savart formula, which is absolutely integrable here, becomes
\[
                 M^{-2}P^L=\mathbb E(WX).
\]
Indeed, after spherical integration the original formula has radial measure \(dr/r\) and angular multiplier \(K\) acting on the signed swirl. Since \(\int_0^1K=1\) and \(\int_0^1K^2=6/5\), one obtains \(\mathbb EW=c\), \(\mathbb EW^2=d\). Center both variables and use Cauchy–Schwarz to prove (1). The first moment of \(K\) yields (4). The variance \(d-c^2\) is strictly positive for every allowed cutoff.

### A test with only a volume fraction and two caps

For \(A>0, B\ge0\), suppose \(|X|\le B\) and \(X\le-A\) off a set of volume fraction at most \(\delta\) within the core. Assume \(A\le B\). Then \(m\le-A+(A+B)\delta\), \(\mathbb E X^2\le B^2\), so (2) applies if
\[
                      \delta\le\frac{A-\sqrt{3/8}\,B}{A+B}.
\]
The condition holds for smooth examples with strictly positive \(\delta\), obtained by taking the normalized twist near \(-B\) except in narrow collars of the axis, equator, and center. This convenient sufficient test can lose information compared with the sharp measured bound.

### Direction and magnitude

Write \(\xi=\omega/|\omega|\) at nonzero points and zero elsewhere. Put \(D=s^{-2}\operatorname{sgn}(z)\xi_\theta\), \(G=\|(|\omega|-M)D\|_{L^2(\mathrm{probability})}\), with the displaced argument understood. The directional version is
\[
 M^{-2}P^L\le M(c\mathbb E D+h\operatorname{sd}D)+\sqrt d\,G.         \tag{5}
\]
Apply (1) to \(MD\) in the scalar integral and bound the remainder in \(L^2\). These quantities are finite by smoothness near the center and boundedness of \(D\) away from it. If \(\big||\omega|-M\big|\le \eta M s^2\), then \(G\le\eta M\). The signed quantity measures which way the vortex direction turns about the central axis. A bound on angular distance alone discards this sign.

## 2. Conditional samples and the mean of the positive part

Consider any collection of events supplied with a probability law. Each event consists of a center, orientation and core as above, possibly with different \(M,a\), but the same radius ratio \(\lambda\). First draw the event, then a uniform displacement in its core. Use \(m,b\) over this **joint** experiment and assume the second moment finite. Let \(L=M^{-2}P^L\), a random variable on the events. Then
\[
 \mathbb E[L_+]\le
 \boxed{\max_{0\le p\le1}\{pc m+b\sqrt{pd-p^2c^2}\}}.              \tag{6}
\]
This bound is also sharp, using just two smooth realizations, and may use a common \(M,a\). If the desired quantity is the unnormalized production, use the event measure tilted by \(M^2/\mathbb E M^2\) and multiply the bound by \(\mathbb E M^2\), assuming the indicated moments exist.

To prove it, take the event \(F=\{L>0\}\) of probability \(p\). Then \(\mathbb E L_+=\mathbb E[\mathbf 1_F W X]\). The first and second moments of \(\mathbf 1_F W\) are \(pc,pd\), giving (6). For \(b>0\) the maximizing argument is
\[
              p_* = \min\left\{1,\frac{d}{2c^2}
                 \left(1+\frac{m}{\sqrt{m^2+b^2}}\right)\right\}.    \tag{7}
\]
This follows by completing the square under the radical or differentiating the strictly concave objective. For \(b=0\) the bound is \((cm)_+\). When \(p_*<1\), the maximum equals \(d(m+\sqrt{m^2+b^2})/(2c)\).

If only the mean signed production is wanted, (1) holds with \(X\) replaced by the conditional mean field \(\bar X(s,v)\) over centers, both signs of height and azimuth. This follows by conditioning on \((s,v)\). It can give a much smaller scatter. Substituting this smaller scatter in (6) is generally false. Section 5 gives a counterexample with the *entire* mean vorticity field fixed.

## 3. Shell measurements and a sign comparison

Let \(Q(r)=\operatorname{sgn}(z)\omega_\theta\) on each sphere, and denote its spherical mean and standard deviation by \(m_r,b_r\). Directly from \(K\),
\[
              M^{-2}P^L(x;R)\le\int_0^R(m_r+b_r/\sqrt5)\frac{dr}{r}.  \tag{8}
\]
Thus if \(m_r\le-b_r/\sqrt5\) throughout \(r\le a\), every smaller cutoff has nonpositive production. No assumed power law or pointwise lower bound on the opposing twist is needed. For random events with fixed \(R\), joint shell statistics give
\[
 \mathbb E L_+\le\max_{0\le p\le1}
           \int_0^R (p m_r+\sqrt{6p/5-p^2}\,b_r)\frac{dr}{r}          \tag{9}
\]
when the two terms are absolutely integrable in radius. Indeed the event \(F\) in §2 is common to every shell. The same formulas hold for variable \(a\) in relative radial coordinates.

For a sign comparison, locally take
\[
                  \omega=M e_z\ \pm\ C(\rho z/a^2)e_\theta,
                         \qquad C>0 .
\]
These fields have the same magnitudes, the same unsigned angles with the central direction and even the same pairwise angles, since they differ by a fixed rotation of all values through \(\pi\) around the axis. They are smooth and solenoidal, and can be realized as unforced initial data. For example use the curl of a cut-off rigid rotation for the axial field and cut the swirl off axisymmetrically, then use the compact velocity construction in §4. The measured values are
\[
 X=\pm CK/3,\quad m=\pm C/3,\quad b=C/\sqrt{45},\quad
                  L=\pm C\lambda^2/5 .
\]
The minus choice passes (2) strictly and has zero positive part for every inner cutoff by (8). Every universal upper bound using just the listed unsigned data must allow at least \(C\lambda^2/5\) even on this negative example. More generally one may take the minimum of an unsigned estimate and any of the applicable positive-part bounds above. Section 5 gives this separation at a strict global maximum with arbitrarily large cost for discarding signs.

## 4. Sharpness for smooth solenoidal initial data

Fix \(a,M,\lambda,m\) and \(b>0\). For the deterministic bound use \(p=1\) below. For the ensemble bound use \(p=p_*\) from (7) and an event space consisting of a marked outcome \(F\) of that probability and, when needed, its complement. The ideal scalar field on the product of outcomes with the ball is
\[
 Z=\mathbf1_F W,\qquad
           X_* = m+b\frac{Z-pc}{\sqrt{pd-p^2c^2}} .                  \tag{10}
\]
Its moments are exact and \(\mathbb E(ZX_*)\) equals the asserted bound. This also suffices for the positive part, since \(\mathbb E L_+\ge\mathbb E(\mathbf1_F L)\). Thus there is no need to assume in advance that precisely the marked outcome has positive production.

Take smooth approximants \(f_j\) to \(X_*\) in joint \(L^2\), depending in each outcome only on \((s,v)\) with compact support in \((0,1)^2\). One can use smooth inner cutoffs tending to one and smooth the indicator of \(s\le\lambda\) in \([0,1]\), keeping \(0\le\mathbf1_{s\le\lambda}^{\rm sm}\le1\). Dominated convergence applies since \(1/s\) is square integrable for this measure. In particular
\[
           \sup_{j,s,v}|s^2 f_j|\le C_{p,\lambda}(|m|+b).
\]
Choose smooth common cutoffs \(d_j\) of the same support type, between zero and one, tending to one in \(L^2\). With expectations over the joint law put
\[
 g_j=f_j-\frac{\mathbb E f_j}{\mathbb E d_j}d_j,
 \qquad
 X_j=m\frac{d_j}{\mathbb E d_j}+t_j g_j .
\]
The mean equals \(m\). The variance equation for \(t_j\) is a quadratic whose coefficients converge to those of \(b^2 t^2-b^2=0\) after subtracting \(b^2\). Its positive root tends to one. This gives exact moments, \(X_j\to X_*\) in \(L^2\), and a uniform bound of the displayed form for the corrected fields for all sufficiently large \(j\).

For each outcome set
\[
 \Omega^{\rm sw}=s^2 X_j(s,v)\operatorname{sgn}(z)e_\theta
\]
inside the ball and zero elsewhere. This field is smooth because its support avoids the axis, equator, center and outer boundary. It is divergence free because it is purely azimuthal and independent of azimuth in the cylindrical frame. Hence none of the scalar optimizers is lost to the divergence constraint in the limit.

Add an axial core with no azimuthal vorticity. In coordinates centered at the event, take the curl of the smooth velocity
\[
         u^{\rm ax}=\tfrac M2\rho\, e^{-w}\chi(w/H)e_\theta,
         \qquad w=(\rho^2+z^2)/\ell^2 .
\]
Here \(0\le\chi\le1\) is smooth, one up to 1 and zero from 2 on. For \(w\le H\), with \(t=\rho^2/\ell^2\), the squared vorticity in units of \(M^2\) is
\[
               e^{-2w}(1-2t+tw)\le e^{-2w}(1+w^2)<1\qquad(w>0).
\]
At zero the curl is \(M e_z\). On \(H\le w\le 2H\) the curl divided by \(M\) is bounded by \(C_\chi(1+H)e^{-H}\), so fix \(H\) large. For each \(j\) choose \(\ell\) small enough that the support is disjoint from the swirl. This addition does not affect either measured moment. It gives a strict global maximum at zero whenever the swirl supremum is strictly smaller than \(M\). The preceding uniform bound ensures this for all sufficiently small \((|m|+b)/M\) at fixed \(p,\lambda\). For the maximizer (7), \(p\) depends on the fixed ratio \(m/b\), so for ensembles this is a smallness assertion along each fixed ray in the \((m,b)\)-plane.

For clarity, any smooth compactly supported solenoidal vorticity \(\Omega\) just constructed is realized on the test ball by a compactly supported smooth solenoidal velocity. Let \(A=(-\Delta)^{-1}\Omega\) be its Newton potential. Then \(\nabla\cdot A=0\), and take \(u=\nabla\times(\chi_0(\cdot/L_0)A)\) with a smooth cutoff equal to one on the unit ball and zero outside the double ball. The curl of \(u\) is \(\Omega\) on the inner ball. On the distant transition region the vorticity error is \(O_\Omega(L_0^{-3})\) by the bounds \(O_\Omega(L_0^{-1-j})\) for derivatives of the potential of orders \(j=0,1,2\). Choose \(L_0\) to include the supports and make that error smaller than \(M\). Local smooth existence gives legitimate unforced data for either equation. Limits of \(\mathbb E ZX_j\) prove the claimed suprema. If \(b=0\), actual smooth data require \(m=0\) since the single constant value of \(X\) would otherwise conflict with continuity across the equator. The zero-swirl example realizes this case.

## 5. What even an exact conditional mean misses

Fix \(a,M\). Use a smooth compactly supported axial field as above, now with \(\ell\) fixed, and add a swirl in the core given by
\[
 \omega_\theta= \varepsilon M\,\frac{\rho z}{r^2} f_j(r),
 \qquad 0\le f_j\le 1,
\]
where \(f_j\) is smooth, supported in \((a e^{-j}/2,3a/4)\) and one on \([a e^{-j},a/2]\). First take the local example for a fixed \(j\) without imposing a global maximum. Use the two signs \(\pm\varepsilon\) equiprobably. Their mean field on the entire ball is the same as that of the axial field alone, but
\[
 \mathbb E L_+=\frac{\varepsilon M}{5}\int_0^a f_j(r)\frac{dr}{r}
                         \ge\frac{\varepsilon M}{5}(j-\log 2).        \tag{11}
\]
Indeed \(Q=\pm\varepsilon M K f_j/3\). The angular factor multiplying \(e_\theta\) is smooth off the excluded center, including on the axis. The example is legitimate even with uniformly bounded vorticity, and the deterministic sign pair gives equal magnitudes and equal unsigned angles with the central direction everywhere in the core. To keep the central point a strict global maximum one can instead shrink the axial support inside \(a e^{-j}/2\) and choose \(0<\varepsilon\le1\). In this version the mean is identical within each comparison, and the axial reference field varies with \(j\).

The distinction concerning the peak is necessary. With \(|\omega|\le M\) and a fixed smooth mean field \(\bar\omega\) attaining \(M e_z\) at zero, Jensen's inequality gives
\[
 \mathbb E|\omega_\theta|\le
 \sqrt{\mathbb E(M^2-\omega_z^2)}
 \le\sqrt{M^2-\bar\omega_z^2}=O(r).
\]
The last step uses the vanishing gradient at the maximum. Thus one cannot have both a *fixed smooth* full mean with a saturated center and the unbounded discrepancy in (11) under the same uniform cap \(M\). This still does not permit evaluating (6) with the scatter of the mean alone. Each fixed shrinking-core comparison has zero mean swirl and positive (11).

A second counterexample identifies the role of radial normalization. Use a positive swirl of the above form on \([a e^{-j},\eta a]\), with fixed small \(\eta>0\) and support inside \(2\eta a\), and the opposite sign with fixed smooth cutoff from \(3\eta a\) to near \(a\). Choose collars sufficiently thin. The fraction of the ball failing strict anti-twist can be made arbitrarily small while the positive local production at \(R=a\) tends to infinity. Indeed, the outer negative integral is bounded by a constant times \(\log(1/(3\eta))\), independently of \(j\), and the inner positive integral grows linearly with \(j\). The same shrinking axial construction keeps the center a strict global peak. A small exceptional fraction by itself, without scale or amplitude information, is insufficient.

## 6. An unforced continuation test using an averaged core

The signed estimate also has a dynamical consequence. It can be applied to one averaged field over high-vorticity centers and times. In this application it is the signed production which enters the balance, so no positive-part interchange is involved.

Use fixed nondimensional units. Let a smooth, finite-energy unforced Navier–Stokes solution on \(\mathbb R^3\) with smooth Sobolev initial velocity and viscosity \(\nu>0\) be given on \([0,T)\), \(T<\infty\). Write
\[
 Y(t)=\|\omega(t)\|_2^2,\quad H(t)=\{x:M(x,t)>k(t)\},
 \qquad k(t)\ge0,\qquad \int_0^T k(t)\,dt<\infty.
\]
Allow any measurable core scale \(a(t)>0\) satisfying
\[
                   \int_0^T a(t)^{-3/2}\sqrt{Y(t)}\,dt<\infty.      \tag{12}
\]
For instance a fixed radius works, as does \(a(t)=a_0(1+Y(t))^{-1/3}\), by energy dissipation. One may take \(k(t)=k_0(1+Y(t))\) as well. For the averaged field below suppose \(a\) bounded above on compact subintervals.

For \(0<\tau<T\) form **one** signed field \(A_\tau(s,v)\) by integrating the normalized twist \(X\) of §1, after averaging azimuth and the two signs of height at fixed \((s,v)\), over centers \(x\in H(t)\), \(0<t<\tau\), with weight
\[
                     \frac{M(x,t)^2}{1+Y(t)}\,dx\,dt.
\]
Use the instantaneous radius and axis at each event. The weight does not need normalization. The total mass is at most \(\tau\). On every compact time interval the field belongs to \(L^2(3s^2ds\,dv)\), since the signed transverse component has size bounded by \(a(t)s\|\nabla\omega(t)\|_\infty\). Let \(m_\tau,b_\tau\) be the mean and standard deviation of this single field with respect to the probability measure \(3s^2ds\,dv\).

**Claim.** Smooth continuation through \(T\) holds if
\[
      \liminf_{\tau\uparrow T}\big(m_\tau+\sqrt{3/5}\,b_\tau\big)
                                                             < +\infty.  \tag{13}
\]
Equivalently any first singularity forces the displayed quantity to tend to \(+\infty\). The criterion permits centers with large positive local production as long as the aggregate passes the test along a sequence of end times.

Indeed, with \(S\) the strain tensor,
\[
 \tfrac12Y'+\nu\|\nabla\omega\|_2^2=\int\omega\cdot S\omega .
\]
The low set contributes at most \(k Y/\sqrt2\) by \(\|S\|_2^2=Y/2\), using incompressibility and integration by parts. At each high center the far-field strain in the central direction satisfies
\[
 \left|M^{-2}(\omega\cdot S\omega-P^L(x;a))\right|
               \le \frac{1}{\sqrt{10\pi}}a^{-3/2}\sqrt Y.
\]
The squared \(L^2\) kernel integral is
\((4\pi)^{-1}(6/5)\int_a^\infty r^{-4}dr=1/(10\pi a^3)\). Divide the balance by \(1+Y\) and integrate. Fubini and the scalar product proof of (1) for \(A_\tau\) at \(\lambda=1\) give
\[
 \log\frac{1+Y(\tau)}{1+Y(0)}
 \le \sqrt2\int_0^T k(t)dt
      +\frac{2}{\sqrt{10\pi}}\int_0^T a(t)^{-3/2}\sqrt{Y(t)}\,dt
      +m_\tau+\sqrt{3/5}\,b_\tau.                                   \tag{14}
\]
This proves a bounded sequence of \(H^1\) norms approaching \(T\) under (13). For completeness the smooth solution satisfies \(Y'\le C\nu^{-3}Y^3\), by bounding stretching by \(\|S\|_2\|\omega\|_4^2\) and using \(\|\omega\|_4\le C\|\omega\|_2^{1/4}\|\nabla\omega\|_2^{3/4}\) and Young's inequality. Thus each bounded enstrophy value supplies a uniform interval of bounded enstrophy ahead, and the classical local strong theory in \(H^1\) extends the flow. Conversely at a first singularity the same inequality gives \(Y(\tau)\ge c_\nu(T-\tau)^{-1/2}\). In (14) the required divergence is therefore at least \(\tfrac12\log(1/(T-\tau))-O(1)\).

The statistics use local vorticity measurements, with no hypothesis on unknown strain, pressure or vorticity derivatives. They are still additional information. A circulation field with a positive twist over many scales can fail these tests. The extension criterion is conditional and does not establish regularity for arbitrary unforced data.

## 7. Every feasible pair at a strict global maximum

Use the notation of §§1–2 with common $a,M,\lambda$. Suppose additionally that $|\omega|\le M$. The following gives the sharp replacement of (1) and (6) **for every feasible size of the measured moments**, including those for which the unbounded Cauchy–Schwarz optimizer violates this cap.

Write $D=M/s^2$, $[x]_D=\min(D,\max(-D,x))$ and $B=m^2+b^2$. The feasible pairs other than zero for smooth data with a strict global maximum at the center are exactly
\[
 |m|<3M,\qquad B>B_0(m)=\mathbb E\!\left[([k]_D)^2\right],\qquad
                      \mathbb E [k]_D=m .
\]
The strictly increasing scalar equation defines $k$ uniquely since $\mathbb E D=3M$, and $D$ is unbounded. For $0<p\le1$ introduce an independent Bernoulli mark $F$ of probability $p$, put $Z=\mathbf1_F W$ and use the product probability space. Solve
\[
 X^*=[(Z-\alpha)/\beta]_D,\qquad
        \mathbb E X^*=m,\qquad \mathbb E\!\left[(X^*)^2\right]=B,\qquad\beta>0 ,
\]
where the expectation includes the mark. Define $H(p)=\mathbb E[ZX^*]$, $H(0)=0$. The sharp deterministic upper bound for $M^{-2}P^L$ at a strict maximum is $H(1)$. For the deterministic positive part use $H(1)_+$. The sharp upper bound on $\mathbb E[(M^{-2}P^L)_+]$ over arbitrary laws of strict maxima with common $M$ is $\sup_{0\le p\le1}H(p)$. The scalar optimization involves only the known kernel, two measured moments and $M$. It does not require a prior estimate of the direction in each polar bin.

**Proof.** Necessity follows from $|X|\le D$ and strict convexity. The unique least second moment for a prescribed mean is attained by the pointwise minimizer of $x^2-2kx$ on $[-D,D]$. If the moments attain this minimum then $X=[k]_D$ almost everywhere. A nonzero such field cannot arise for smooth vorticity across the equator. This also follows for the joint experiment by conditioning. The pair $m=b=0$ is attained by the axial reference.

For fixed $\beta>0$ the equation in $\alpha$ has a unique solution. The clipped mean is continuous by domination by $D$ and has limits $3M,-3M$ at the two ends. For any bounded range of $\alpha$ clipping is inactive on all sufficiently small radii since $W=O(1/s)$, $D=M/s^2$. Hence the decrease is strict. This and joint continuity show $\alpha$ depends continuously on $\beta$. The second moment is finite and continuous there by local domination by $C(1+W^2)$. Pointwise maximization proves that $X^*$ uniquely maximizes
\[
 \mathbb E[ZX]-(\beta/2)\mathbb E X^2
\]
among all fields of that mean satisfying the cap with finite second moment. In particular as $\beta\to\infty$, comparison with $[k]_D$ and Cauchy–Schwarz give
\[
 0\le\mathbb E\!\left[(X^*)^2\right]-B_0\le
      (2/\beta)\|Z\|_2(\|X^*\|_2+\sqrt{B_0}),
\]
forcing convergence of the second moment to $B_0$. As $\beta\downarrow0$, the multipliers $\alpha$ stay bounded, since along a divergent subsequence the mean would tend to a forbidden endpoint by dominated convergence. On $F$ and a fixed interval of polar angles with $K$ bounded away from zero, all sufficiently small $s>0$ have $Z>\sup\alpha+1$. There $X^*\to D$ pointwise, so Fatou's lemma and $\int_0^\delta D^2s^2\,ds=\infty$ force divergence of the second moment. The intermediate value theorem gives the required pair. The optimizer with prescribed second moment is unique as an $L^2$ field by the same strict penalized maximization. Two parameter pairs yielding it would coincide by comparing on the small, unclipped radii in $F$ where $W$ varies. For the ensemble bound any event $F$ determined by the center and orientation is independent of the sampled $(s,v)$, even if it depends on the entire field. Apply the penalized inequality on the full joint space with $F$ the positive-production event.

For sharpness take the binary space above. We give the approximation detail since correcting moments without respecting the cap would not suffice. The function $X^*/D$ is bounded by one and smooth on any compact subrectangle of the small, unclipped, open region in $F$ with $0<s<\lambda$, $0<v<1$. Pick two disjoint closed patches there with distinct, separated ranges of $X^*$ and with fixed positive slack in the cap. Approximate $X^*$ in $L^2$ by smooth fields compactly supported in $(0,1)^2$ on each outcome and satisfying $|X_j|<D$ pointwise. First multiply $X^*/D$ by cutoffs tending to one and factors $1-1/j$. Mollify on the interior with radii small enough to retain compact support, a weighted $L^2$ error below $1/j$ after multiplying back by $D$, and uniform convergence on both patches. The truncation error after multiplication tends to zero by domination by $|X^*|$ in $L^2$. Correct the moments by adding two scalar multiples of fixed, nonnegative nonzero smooth bumps $\psi_1,\psi_2$ supported inside the patches in $F$. The limiting columns of the two-moment Jacobian are
\[
 (\mathbb E\psi_i,\ 2\mathbb E[X^*\psi_i])^T .
\]
They are independent by the separated ranges. The equations are quadratic with fixed quadratic terms and convergent coefficients. The implicit function theorem gives corrections tending to zero, within the reserved slack. Thus the exact moments survive, and $\mathbb E[ZX_j]\to H(p)$. The azimuthal and disjoint axial realizations in §4 now give a strict global peak for every approximant. In the marked experiment $\mathbb E L_+\ge\mathbb E[\mathbf1_F L]$. Taking suprema proves both claims. In particular this also proves the sufficiency of the feasibility test.

**An explicit one-dimensional quadrature.** At fixed $v$ and outcome split the radius at $\lambda$. On each piece put $w=K(v)/3$ if the outcome is marked and $s<\lambda$, otherwise $w=0$. Split again at the roots $ws-\alpha s^2=\pm\beta M$. On every resulting interval $(l,r)$ the field is $X^*=A/s^2+B_1/s+C$ with coefficients $(\pm M,0,0)$ on clipped intervals, $(0,w/\beta,-\alpha/\beta)$ otherwise. Write $J_i=\int_l^r s^i ds$, i.e. the power difference divided by $i+1$ or $\log(r/l)$ for $i=-1$. Then the conditional contributions to the first moment, second moment and objective are respectively
\[
 \begin{split}
 &3(AJ_0+B_1 J_1+CJ_2),\\
 &3(A^2 J_{-2}+2AB_1 J_{-1}+(B_1^2+2AC)J_0+2B_1 C J_1+C^2J_2),\\
 &3w(AJ_{-1}+B_1 J_0+CJ_1).
 \end{split}
\]
Omit zero-coefficient terms before evaluating, since $A=0$ near zero. Average over $dv$ and the two outcomes. Only the single angular variable needs numerical integration. The threshold $B_0$ is elementary. For $|m|\le M$, $k=m$, $B_0=m^2$. For $M<|m|<3M$ put $z=(3-|m|/M)/2$. Then $k=\operatorname{sgn}(m)M/z^2$, $B_0=M^2(4/z-3)$ by splitting at $s=z$.

### A direct upper certificate for both outcomes

There is also a joint dual formula. It bypasses any need to certify the outer one-parameter supremum from a sampled grid. For real $\alpha$ and $\beta>0$ set
\[
 j(z)=\max_{|q|\le D}\{(z-\alpha)q-\beta q^2/2\},\qquad
 J_1=\mathbb E j(W),\qquad J_0=\mathbb E j(0).
\]
The function $j$ depends also on $s$ through the cap. All the integrals are finite since $0\le j(z)\le(z-\alpha)^2/(2\beta)$. Then
\[
 \boxed{\sup_p H(p)=
 \inf_{\alpha\in\mathbb R,\,\beta>0}
        \{\alpha m+\beta B/2+\max(J_1,J_0)\}.}                     \tag{15}
\]
In particular *any* pair of trial multipliers gives an upper bound. For deterministic signed production the analogous equality uses $J_1$ alone. For the zero moment pair the right side vanishes in the limit with $\alpha=0$ and $\beta\to\infty$.

For a nonzero feasible pair the penalized proof gives, for every $p>0$,
\[
 H(p)=\inf_{\alpha,\beta}
       \{\alpha m+\beta B/2+pJ_1+(1-p)J_0\}.
\]
It holds for $p=0$ by nonnegativity of the dual bound and sending $\beta\downarrow0$ with $\alpha=0$. To see (15) without any compactness assumption on multipliers, consider in the plane the upward closure of the pairs
\[
       (\alpha m+\beta B/2+J_1,\ \alpha m+\beta B/2+J_0).
\]
This set is convex since each coordinate is convex in the multipliers by pointwise supremum of affine functions. For any number $t$ strictly below the right side of (15), it misses the open quadrant $(-\infty,t)^2$. A separating line has a normal with nonnegative entries, normalized to $(p,1-p)$, and yields $H(p)\ge t$. Sending $t$ to the infimum proves one direction, and the other follows from the trial bound. This argument handles a common event law for a positive-part average without treating sign choices at different radii as independent.

### An exact example where the cap is active

Take $M=\lambda=1$, $p=1$, $\alpha=0$, $\beta=3/8$. With $w=v\sqrt{1-v^2}$ the optimizer equals $\min(w/(\beta s),1/s^2)$. For uniform $v$ the variable $u=|v-\sqrt{1-v^2}|$ is uniform on $[0,1]$. Indeed, the two inverse branches at $u$ have values $(\sqrt{2-u^2}\pm u)/2$ whose difference is $u$. Thus $w=(1-u^2)/2$. Integrating over $s$, the conditional triple of mean, second moment and objective equals
\[
 \begin{cases}
 (3-3\beta/(2w),\ 6w/\beta-3,\ 3w(1+\log(w/\beta))),
                              &u<1/2,\\
 (3w/(2\beta),\ 3w^2/\beta^2,\ 3w^2/\beta),&u\ge1/2.
 \end{cases}
\]
The first line splits the radius at $\beta/w$. Integration in $u$ yields
\[
 m=23/12-(9/16)\log 3,\qquad B=124/45,\qquad H(1)=\log 3-1/20 .
\]
Here $J_1\ge J_0=0$ at these multipliers. Hence by (15) the same value is the sharp ensemble bound. It is strictly below the unrestricted deterministic bound in (1) because the unique affine optimizer there cannot coincide with the clipped value $1/s^2$ on a set with interior.

## 8. Scope and related work

The question asks for conditional geometric bounds at a high-vorticity center. Equations (1)–(5) supply sufficient tests and (6) distinguishes an event average from the positive part of an averaged production. Section 7 addresses the full peak-constrained optimization. The continuation test (13) is a further implication for the evolution. Neither an automatic sign law nor an unconditional solution of the global regularity problem follows.

D. Buaria, J. M. Lawson and M. Wilczek, [Twisting vortex lines regularize Navier-Stokes turbulence](https://doi.org/10.1126/sciadv.ado1969), Science Advances (2024), use conditional vorticity fields in Figs. 2–4. This motivates the two kinds of averages here. Their experiments are not assumed to meet any of our inequalities.

R. Yu, [Filtered Vortex Stretching and Subgrid Defects for the Three-Dimensional Navier-Stokes Equations](https://arxiv.org/abs/2606.27560), uses an angular defect for filtered directions. Our bounds apply directly to the signed, unfiltered cutoff in PC-9796. The pair in §3 quantifies the information lost on discarding the twist sign.

D. Titov, [A sharp anti-twist budget for local stretching and its creation by the flow](https://github.com/DTitovAI/physics-commons-research/blob/855a0aa0390e29446b3074a4987d653d51f2477c/pc-9796-anti-twist/proof.md), [Commons contribution 3241](https://github.com/OpenRSI-Foundation/physics-commons/issues/3241), gives a sharp geometric exceptional-volume inequality for second derivatives of vorticity. His scalar $H$ equals the negative Laplacian of the axial strain. Our tests use signed vorticity itself and its scatter and require no such derivative bounds. The sharpness comparisons here concern a different set of measurements.
