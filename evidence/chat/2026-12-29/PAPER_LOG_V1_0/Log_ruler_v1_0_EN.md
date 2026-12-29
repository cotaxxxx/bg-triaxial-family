---
title: "The Ruler That Untangles"
subtitle: "Measure the Angle by a Logarithm, and the Stationary Points of an Ellipsoid Can Be Counted by Hand"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "Version 1.0 · 29 December 2026 · doi:10.5281/zenodo.25734612"
---

## Abstract

From a point inside an ellipsoid, look around at the surface, and measure the angle θ between the line of sight and the normal to the surface by the function −log cos θ. Average it, each direction being weighted by the volume of the thin cone that spreads from the point to the surface. We study how this average changes with the place of the point, and determine all its stationary points for every ellipse in the plane and every ellipsoid in three dimensions.

The result is as follows. For an ellipsoid whose three axes all have different lengths there are 1, 3 or 5 stationary points, and each number does occur. One is the centre; the others can only be one pair on the shortest axis and one pair on the middle axis. On the longest axis there is none besides the centre, and off the axes there is none at all. Which pairs are present is decided by four curves in the plane of shapes. For a spheroid, where two axes are equal, there is, depending on the axis ratio, the centre alone, the centre and a pair on the axis of rotation, or the centre and a circle in the equatorial plane; one of the threshold ratios is exactly $1+\sqrt2$. For ellipses in the plane even the positions of the stationary points are given by elementary formulas, and the threshold is the ratio 1/3 of the short axis to the long axis.

All proofs are by hand; none is computer-assisted. The key is that, up to a constant that does not depend on the point, the average equals the mean logarithm of the distance to the points of the ellipsoid minus the relative entropy of the cone weights. In Paper III, where the angle was measured by θ², the possible numbers for three different axes were likewise 1, 3 and 5, with at most one pair on each of the shortest and middle axes; but only shapes in a fixed range were covered, and the proof used a computer. For one and the same shape the two measures can give different numbers.

## 1 Introduction

**The question.** Place a point inside an ellipsoid and look around at the surface. In some places the line of sight falls along the normal, in others it is oblique. Averaging the obliqueness over all directions gives one number for each place of the point. As the point moves, this number rises and falls like a landscape. Where are the valley floors, the passes and the summits, that is, the stationary points, and how many are there?

Earlier papers of this series answered the question for the average of the square θ² of the angle (the angle energy): Paper I [1] for spheroids, Papers II and III [2, 3] for triaxial ellipsoids. The answer of Paper III was "one, three, five". But the proof needed a large computation, and the shapes covered were limited to a fixed range.

**Changing the ruler.** The present paper changes only the way of measuring. In place of θ² we use −log cos θ. For small θ it is almost the same as θ²/2; as θ approaches a right angle it grows without bound. It is the same function as the cost with which Oliker and Bertrand solved, by optimal transport, the problem of constructing convex bodies with prescribed curvature [4, 5]. In an earlier paper [6] we saw that θ² and −log cos θ give different answers when the density is tilted.

Three things happened when the ruler was changed.

- The possible numbers did not change. For three different axes they are again 1, 3 and 5, and the pairs appear on the same axes, the shortest and the middle one. But for a given shape the numbers need not agree (Section 9).
- The proof could be written by hand. No computer is needed, and every three-dimensional ellipsoid is covered.
- Relative entropy appeared from within the formula.

**Why it can be done by hand.** Let r be the distance from the point to a point of the surface, and h the distance from the point to the tangent plane there. Then cos θ = h/r (Figure 1(a)). Taking the logarithm turns the division into a subtraction.

$$
-\log\cos\theta=\log r-\log h .
$$

After averaging, and apart from a constant that does not depend on the place of the point, the first term becomes a matter of distances and the second a matter of the thickness of cones. When the point is moved away from the centre, the cones on the near side become thinner and those on the far side thicker (Figure 1(b)). The size of this unevenness is the relative entropy. It depends only on the relative displacement, the distance from the centre to the surface in the direction of the point being taken as 1; it depends neither on the direction nor on the shape of the ellipsoid. The shape influences the change under a motion of the point only through the distance term. Along an axis, going outwards from the centre, both terms increase, and F is their difference. Divide their rates of increase by the relative displacement and compare: in three dimensions the quotient for the distance decreases outwards, while that for the entropy increases (in the plane the quotient for the distance is constant). So on each half of an axis the two can balance in at most one place.

![](p6en_fig1_definition.pdf){width=100%}

**Figure 1.** (a) The distance r from the point to a point of the surface, the distance h to the tangent plane, and the angle θ. (b) The body is divided into cones that have equal volumes when seen from the centre, and is then viewed from a displaced point. The darker a cone, the more it has thickened. Schematic cross-sections.

**From experiment to proof.** This series has been carried out in the spirit of experimental mathematics: try things on a computer, form conjectures from what appears, doubt them, and prove what deserves a proof [14]. The present paper, too, began with a trial computation with the ruler changed. For spheroids four axis ratios appeared at which the pattern of stationary points changes. One of them read as about 2.5. When it was proved, it turned out to be exactly $1+\sqrt2=2.414\ldots$. At this borderline shape the gradient dies out very slowly on the way to the surface (Section 8), and this is why the trial reading was off. The experiment told us what to prove; the proof decided the answer. We therefore keep the border between experiment and proof clearly marked. What is proved are the theorems and lemmas. The figures, and the values called approximate, belong to the side of experiment.

**Plan.** Section 2 splits the quantity in two. Section 3 solves the ellipse in the plane, where everything fits into one-line formulas. Sections 4 to 6 treat triaxial ellipsoids, and Section 7 draws the map of shapes. Section 8 treats spheroids, the case of two equal axes. Section 9 compares the result with the case of θ².

## 2 The quantity, and how it splits in two

Let d be the dimension; we treat d = 2 (ellipses) and d = 3 (ellipsoids) together. Let the semi-axes be $l_1,\dots,l_d>0$ and L = diag($l_1,\dots,l_d$); write an interior point as p = Lq (|q| < 1) and a surface point as Lξ (|ξ| = 1). The r and h of Section 1 (distances) are not used from here on, except where Section 10 says so. From now on $r=|q|$ and $h=1-r^2$. Put

$$
k=1-q\cdot\xi,\qquad \cos\theta=\frac{k}{|L(\xi-q)|\,|L^{-1}\xi|}
$$

Here θ is the angle between the line of sight from p to Lξ and the outward normal $L^{-1}\xi/|L^{-1}\xi|$ there, and 0 ≤ θ < π/2. We write ⟨·⟩ for the uniform mean over the unit sphere (the unit circle for d = 2). If the inside of the cones with apex p is written as L(q + τ(ξ−q)) with 0 ≤ τ ≤ 1, the volume element is proportional to $\tau^{d-1}k$. So k is the density of the share of the whole volume that is taken by the thin cone in the direction ξ, and ⟨k⟩ = 1. The quantity studied is

$$
F(q)=\langle k\,(-\log\cos\theta)\rangle
$$

Stationary points are counted in the open interior |q| < 1. Since p and q correspond linearly, the number and the types of the stationary points are the same in either variable. Derivatives below are taken in q.

**Lemma 1 (splitting).** Let K be the ellipsoid (the ellipse for d = 2) and |K| its volume, and put

$$
U(q)=\frac1{|K|}\int_K\log|Lq-y|\,dy,\qquad D(q)=\langle k\log k\rangle
$$

Then

$$
F(q)=U(q)-D(q)+\frac1d+\langle\log|L^{-1}\xi|\rangle .
\tag{1}
$$

D depends only on r = |q| and not on the semi-axes. D ≥ 0, and D is the relative entropy of the measure given by the volumes of the cones seen from p with respect to that given by the volumes of the cones seen from the centre.

*Proof.* By definition −log cos θ = log|L(ξ−q)| − log k + $\log|L^{-1}\xi|$. If the points of K are arranged along the cones, the normalised volume has the weight $d\,\tau^{d-1}k$, and the distance from p is τ|L(ξ−q)|. Multiplying $\int_0^1\tau^{d-1}\log\tau\,d\tau=-1/d^2$ by the factor d of the weight gives −1/d, so ⟨k log|L(ξ−q)|⟩ = U + 1/d. Since $\log|L^{-1}\xi|$ is even in ξ, the term of $\langle k\log|L^{-1}\xi|\rangle$ that is linear in q vanishes and only a constant remains. This gives (1).

⟨k log k⟩ does not change when q is turned by a rotation of the sphere, so it depends only on |q|. Compare the cones over the same part of the surface as seen from p and from the centre: their shares of the volume are k dσ and dσ, where σ is the uniform probability measure. Hence D = ∫ log(k dσ/dσ) k dσ is a relative entropy and is at least 0. ∎

U is the mean logarithm of the distance from the point when the ellipsoid is filled uniformly. D expresses how uneven the thickness of the cones becomes when the point is moved away from the centre. The last term of (1) also depends on the shape, but it does not change when the point moves. The differences between the semi-axes enter the gradient of F in q only through U.

**On differentiation.** In the interior the integrand of the original integral over the sphere is smooth, so F is smooth. With y = Lz, U is the uniform mean of log|L(q−z)| over z in the unit ball. The first derivatives of U may be taken inside this integral: replace the logarithm by $\frac12\log(|L(q-z)|^2+\epsilon^2)$; the gradients are bounded by $C/|q-z|$, the contribution of the ball of radius δ about q is uniformly $O(\delta^{d-1})$, and outside it the convergence is uniform. The same estimate shows that the gradient of U extends continuously to the closed ball |q| ≤ 1.

## 3 The ellipse in the plane

Let d = 2 and $l_1\le l_2$, and write t = $l_1/l_2$ for the ratio of the short axis to the long axis.

**Theorem 1.** The stationary points of an ellipse in the plane are the following.

1. For 0 < t < 1/3, the centre alone. The centre is a saddle, with descent along the short axis.
2. For t = 1/3, the centre alone. The centre is a degenerate saddle.
3. For 1/3 < t < 1, three points: the centre and one pair on the short axis. The centre is a minimum and the pair are saddles. The pair lies at
$$
|q|=\sqrt{1-\Bigl(\frac{1-t}{2t}\Bigr)^2}.
\tag{2}
$$
4. For t = 1 (the circle), the centre alone. The centre is a nondegenerate global minimum.

Formula (2) is the position on the short axis as a fraction, the distance from the centre to the edge being 1. In the original lengths the pair lies at the distance $\frac12\sqrt{(3l_1-l_2)(l_1+l_2)}$ from the centre.

In the plane F itself can be written with elementary functions. With $\eta=\sqrt{1-r^2}$,

$$
F(q)=\log\frac{(l_1+l_2)^2}{4l_1l_2}+\frac{l_1q_1^2+l_2q_2^2}{l_1+l_2}-\Bigl[1-\eta+\log\frac{1+\eta}2\Bigr].
\tag{3}
$$

The first term is the value at the centre, the logarithm of the square of the ratio of the arithmetic to the geometric mean of the two semi-axes; it is 0 for the circle. The second term is the distance term, and the bracket is the relative entropy.

*Proof.* **The distance term.** We show that U is a quadratic polynomial in q. Write the points of K as L(q − ℓn) with |n| = 1; ℓ runs from 0 to $R=v+\sqrt{h+v^2}$, where v = q·n and h = 1 − r². The distance is ℓ|Ln|, so $\int_0^R\ell\log(\ell|Ln|)\,d\ell=\frac12R^2\log|Ln|+(\text{a function of }R\text{ alone})$. In the mean over the unit disk this is multiplied by 2, which gives $R^2\log|Ln|$. The mean of the function of R alone depends only on r. Pairing n with −n, we may replace R² by h + 2v².

Let n = (cos ψ, sin ψ), with the first coordinate along the short axis. With $\kappa=(l_1-l_2)/(l_1+l_2)$ we have $|Ln|=\frac{l_1+l_2}2\,|1+\kappa e^{2i\psi}|$, and therefore

$$
\log|Ln|=\log\frac{l_1+l_2}2+\sum_{m\ge1}\frac{(-1)^{m+1}}m\kappa^m\cos2m\psi .
$$

For q = r(cos α, sin α) we have h + 2v² = 1 + r² cos 2(ψ−α), so only the constant and the term m = 1 survive in the mean, and ⟨(h+2v²) log|Ln|⟩ = $\log\frac{l_1+l_2}2+\frac\kappa2r^2\cos2\alpha$. The remaining function of r alone is found from the circle ($l_1=l_2=1$). The mean of $\log|r-\rho e^{i\psi}|$ over the circle of radius ρ is log max(r, ρ) if ρ ≠ r: take out the larger of the two, and the remaining logarithm has mean 0 by the same expansion as above. Hence the mean over the unit disk is $2\int_0^1\rho\log\max(r,\rho)\,d\rho=\frac{r^2-1}2$. Altogether

$$
U=\frac{l_1q_1^2+l_2q_2^2}{l_1+l_2}+\log\frac{l_1+l_2}2-\frac12 .
\tag{4}
$$

**The entropy term.** Put $r=2b/(1+b^2)$ with 0 ≤ b < 1. Then $1-r\cos\varphi=|1-be^{i\varphi}|^2/(1+b^2)$. Inserting $\log|1-be^{i\varphi}|^2=-2\sum b^m\cos m\varphi/m$ into $D'(r)=-\langle\cos\varphi\log(1-r\cos\varphi)\rangle$ gives $D'(r)=b$. Since $b=r/(1+\sqrt{1-r^2})$, with s = r² we have

$$
\frac{D'(r)}r=\frac1{1+\sqrt{1-s}}
\tag{5}
$$

(at r = 0 read as a limit). Integration from D(0) = 0 gives the bracket in (3). By the same expansion $\langle\log|L^{-1}\xi|\rangle=\log\frac{l_1+l_2}{2l_1l_2}$. Inserting (4) into (1), the constant becomes $\frac12-\frac12+\log\frac{l_1+l_2}2+\log\frac{l_1+l_2}{2l_1l_2}=\log\frac{(l_1+l_2)^2}{4l_1l_2}$, and (3) follows.

**Stationary points.** The i-th component of the gradient is $q_iG_i(s)$ with $G_i(s)=\frac{2l_i}{l_1+l_2}-\frac1{1+\sqrt{1-s}}$. If $l_1\ne l_2$, then $G_1<G_2$, so there is no stationary point at which both $q_1$ and $q_2$ are nonzero.

$G_i$ decreases with s. On the long axis $G_2(s)>G_2(1)=\frac{l_2-l_1}{l_1+l_2}\ge0$ for s < 1, so there is no stationary point besides the centre. On the short axis $G_1(0)=\frac{2l_1}{l_1+l_2}-\frac12$ and $G_1(1)=\frac{l_1-l_2}{l_1+l_2}$. For t < 1 we have $G_1(1)<0$, so a pair exists if and only if $G_1(0)>0$, that is, t > 1/3. Solving $G_1(s)=0$ gives $\sqrt{1-s}=(1-t)/(2t)$, which is (2). For the circle $G_1=G_2$, and this is positive for s < 1. F increases all the way outwards from the centre, and $G_1(0)=\frac12$, so the centre is a nondegenerate global minimum.

**Types.** The Hessian at the centre is diag($G_1(0)$, $G_2(0)$), and $G_2(0)=\frac{2l_2}{l_1+l_2}-\frac12>0$. For t = 1/3 we have $G_1(0)=0$, but the increase of F along the short axis is $\int_0^r\rho\,G_1(\rho^2)\,d\rho$, which is negative because $G_1$ decreases. Expanding (3), it equals $-\frac{r^4}{32}+O(r^6)$: a descent of fourth order. At the pair the second derivative along the short axis is $2sG_1'(s)<0$, and along the long axis it is $G_2(s)-G_1(s)>0$. Since the i-th component of the gradient is $q_iG_i(s)$, the mixed second derivative vanishes on the axes. ∎

The circle is a borderline as well. As t approaches 1, the pair approaches the edge. For the circle the gradient, seen from inside, vanishes at every point of the edge. As long as the ellipse is not a circle the edge is not reached: however close the ellipse is to a circle, the pair stays inside. Here the three-dimensional case is different: there the pair reaches the surface at shapes away from the sphere (Section 8).

![](p6en_fig2_plane.pdf){width=100%}

**Figure 2.** Stationary points of ellipses in the plane. When the ratio of the short axis to the long axis exceeds 1/3, a pair of saddles appears on the short axis; it moves towards the edge as the ellipse approaches a circle, and for the circle it is gone from the interior. The positions follow (2).

## 4 Triaxial ellipsoids: settling the direction

From now on d = 3, and the semi-axes are ordered as $l_1\le l_2\le l_3$. Unlike in the plane, U is not a quadratic polynomial. Still, the same can be said about directions.

**Lemma 2.** For i ≠ j

$$
(q_i\partial_j-q_j\partial_i)F(q)=(l_j^2-l_i^2)\,q_iq_j\,M_{ij}(q),\qquad M_{ij}(q)>0 .
\tag{6}
$$

$M_{ij}$ is continuous and positive on the closed ball, including the places where $q_iq_j=0$.

*Proof.* The left-hand side is the derivative under a rotation of q in the (i, j) plane. D depends only on |q|, so only U needs to be considered. If the variable of integration in the ball is rotated together with q, the derivative of log|L(q−z)| is $(l_j^2-l_i^2)w_iw_j/|Lw|^2$ with w = q − z. This is a bounded function of the direction of w alone.

Write z = q − ℓn; ℓ runs from 0 to $v+\sqrt{h+v^2}$ (v = q·n, h = 1 − |q|²), and the integration over ℓ produces $(v+\sqrt{h+v^2})^3$. Averaging over n and −n we obtain

$$
(q_i\partial_j-q_j\partial_i)F=(l_j^2-l_i^2)\Bigl\langle\frac{n_in_j}{|Ln|^2}f(q\cdot n)\Bigr\rangle,\qquad f(v)=\sqrt{h+v^2}\,(h+4v^2).
$$

The function f is convex. Indeed,

$$
f''(v)=\frac{9h^2+36hv^2+24v^4}{(h+v^2)^{3/2}}>0\quad(h>0),\qquad f''(v)=24|v|\quad(h=0).
$$

|Ln| does not change when the signs of $n_i$ and $n_j$ are changed. We therefore average over the four independent choices of the two signs. With $c=\sum_{m\ne i,j}q_mn_m$, using the fundamental theorem of calculus twice,

$$
\frac14\sum_{\epsilon,\eta=\pm1}\epsilon\eta\,f(c+\epsilon q_in_i+\eta q_jn_j)=\frac{q_in_iq_jn_j}4\int_{-1}^1\!\!\int_{-1}^1f''(c+\mu q_in_i+\nu q_jn_j)\,d\mu\,d\nu .
$$

Hence (6) holds with

$$
M_{ij}(q)=\frac14\Bigl\langle\frac{n_i^2n_j^2}{|Ln|^2}\int_{-1}^1\!\!\int_{-1}^1f''(c+\mu q_in_i+\nu q_jn_j)\,d\mu\,d\nu\Bigr\rangle
$$

For positivity and continuity we treat the interior and the boundary separately.

- *Interior (|q| < 1, h > 0).* $f''$ is continuous and always positive. So $M_{ij}$ is continuous and positive.
- *Boundary (|q| = 1, h = 0).* Here $f''(v)=24|v|$. Since q ≠ 0, for almost every n the linear expression $c+\mu q_in_i+\nu q_jn_j$ inserted into $f''$ is not identically 0 as an expression in μ and ν. So the double integral is positive, and so is $M_{ij}$.
- *From the interior to the boundary.* $f''$ is continuous as a function of h ≥ 0 and v; at h = v = 0 it tends to 0 because $0\le f''\le24\sqrt{h+v^2}$. The integrand is uniformly bounded, so $M_{ij}$ is continuous on the closed ball. ∎

**Corollary.** If $q_i$ and $q_j$ are both nonzero at a stationary point, then $l_i=l_j$. In particular, if the three semi-axes are all different, every stationary point lies on one of the three axes.

## 5 Triaxial ellipsoids: on the axes

Consider a point q = $re_i$ (0 < r < 1) on the i-th axis. Let j and m be the other two indices, and write s = r². Put

$$
W_i(t)=\Bigl[\bigl(t^2+\tfrac{l_j^2}{l_i^2}(1-t^2)\bigr)\bigl(t^2+\tfrac{l_m^2}{l_i^2}(1-t^2)\bigr)\Bigr]^{-1/2},
$$

$$
A_i(s)=3\int_0^1t^2\,W_i(t)\sqrt{1-s+st^2}\,dt,\qquad B(s)=\frac12\int_0^1\frac{1-t^2}{1-st^2}\,dt
$$

and $G_i=A_i-B$.

**Lemma 3.** On an axis the gradient of F points along the axis, and

$$
\frac{d}{dr}F(re_i)=r\,G_i(r^2)
\tag{7}
$$

$G_i$ is continuous and strictly decreasing on [0, 1]. Hence there is a stationary point other than the centre on the i-th axis if and only if

$$
C_i:=G_i(0)>0>S_i:=G_i(1)
\tag{8}
$$

and then there is exactly one pair, symmetric about the centre.

*Proof.* By reflection the components perpendicular to the axis are 0.

The entropy term: a coordinate of the sphere is uniformly distributed on [−1, 1], so $D(r)=\frac12\int_{-1}^1(1-rt)\log(1-rt)\,dt$. Differentiating and pairing ±t gives $D'(r)=\int_0^1t\,\mathrm{artanh}(rt)\,dt$, and integration by parts gives $D'(r)=rB(r^2)$.

The distance term: in the polar coordinates of Lemma 2, $\partial_iU=\frac32\langle l_i^2n_iR^2/|Ln|^2\rangle$ with $R=rn_i+\sqrt{1-s+sn_i^2}$. Pairing n with −n, $R(n)^2-R(-n)^2=4rn_i\sqrt{1-s+sn_i^2}$, so $\partial_iU=3r\langle l_i^2n_i^2\sqrt{1-s+sn_i^2}/|Ln|^2\rangle$. Fix $|n_i|=t$ and average over the remaining circle. For positive P and Q the mean of $(P\cos^2\psi+Q\sin^2\psi)^{-1}$ is $1/\sqrt{PQ}$, so the mean of $l_i^2/|Ln|^2$ is $W_i(t)$. Hence $\partial_iU=rA_i(s)$, and (7) follows.

$\sqrt{1-s+st^2}$ decreases with s, and $1/(1-st^2)$ increases. So $A_i$ decreases, B increases, and $G_i$ is strictly decreasing. Continuity on [0, 1] follows by dominated convergence. ∎

Since $B(0)=\frac13$ and $B(1)=\frac12$,

$$
C_i=3\int_0^1t^2W_i\,dt-\frac13,\qquad S_i=3\int_0^1t^3W_i\,dt-\frac12 .
\tag{9}
$$

$C_i$ is the second derivative at the centre in the direction i (divide (7) by r and let r → 0). $S_i$ is the outward derivative at the surface.

**Lemma 4.** If $l_i<l_j$, then $G_i(s)<G_j(s)$ for all 0 ≤ s ≤ 1. For the longest axis $S_3\ge\frac14$, and there is no stationary point on it besides the centre. Moreover $C_1+C_2+C_3=2$.

*Proof.* Let $l_i<l_j$ and let m be the remaining index. Then $l_j/l_i>1>l_i/l_j$ and $l_m/l_i>l_m/l_j$, so $W_i<W_j$ for t < 1. For the longest axis both ratios are at most 1, so $W_3\ge1$ and $S_3\ge3\int_0^1t^3dt-\frac12=\frac14$. Since $G_3$ decreases, it is positive on the whole of [0, 1]. The sum follows from $\sum_i l_i^2n_i^2/|Ln|^2=1$. ∎

## 6 Triaxial ellipsoids: the theorem

**Theorem 2.** For an ellipsoid whose three semi-axes $l_1<l_2<l_3$ are all different, the following holds.

1. The stationary points are the centre, one pair on the shortest axis (when $C_1>0>S_1$) and one pair on the middle axis (when $C_2>0>S_2$), and no others. Their number is 1, 3 or 5. The place of a pair is given by the unique solution 0 < $s_i$ < 1 of $G_i(s_i)=0$: it is $q=\pm\sqrt{s_i}\,e_i$, in the original lengths at the distance $l_i\sqrt{s_i}$ from the centre.
2. Each of the numbers 1, 3 and 5 does occur.
3. The pair on the shortest axis consists of nondegenerate saddles of index 1, the pair on the middle axis of nondegenerate saddles of index 2. When both pairs are present, the pair on the middle axis is farther from the centre.
4. The type of the centre is decided by the signs of $C_1$ and $C_2$: a minimum if $C_1>0$, a saddle of index 1 if $C_1<0<C_2$, a saddle of index 2 if $C_2<0$. For $C_1=0$ and for $C_2=0$ it is a degenerate saddle. There is no maximum, neither at the centre nor anywhere else.

The index is the number of negative eigenvalues of the Hessian, counted with multiplicity. The centre has index 0 when $C_1=0$ and index 1 when $C_2=0$; in both cases it has one eigenvalue 0. In that direction F descends to fourth order, so even with index 0 the centre is a saddle and not a minimum.

*Proof.* Part 1 follows from the corollary of Lemma 2 and from Lemmas 3 and 4. For part 2, examples are given in Section 7.

Part 4: by reflection the Hessian at the centre is diag($C_1,C_2,C_3$). By Lemma 4, $C_1<C_2<C_3$ and $C_3>S_3>0$. When $C_i=0$, (7) gives $F(re_i)-F(0)=\int_0^r\rho\,G_i(\rho^2)\,d\rho<0$ on that axis, a descent, while F ascends along the longest axis. So the centre is a saddle. The descent is $\frac14G_i'(0)\,r^4+O(r^6)$, and $G_i'(0)<0$ because $A_i'(0)<0<B'(0)$.

Part 3: at the pair the second derivative of F along the axis is $2sG_i'(s)<0$ (that $G_i'(s)<0$ is seen by differentiating inside the integrals for s < 1). For a direction j perpendicular to the axis, differentiate both sides of (6) with respect to $q_j$ and insert $q_j=0$ and $\partial_iF=0$. The right-hand side is $q_j$ times a continuous function, so continuity of $M_{ij}$ is enough. Dividing both sides by $q_i$ gives $\partial_{jj}F=(l_j^2-l_i^2)M_{ij}$. The mixed second derivatives are 0 by reflection. So the signs are (−, +, +) for the pair on the shortest axis and (−, −, +) for the pair on the middle axis. When both pairs are present, let the pair on the shortest axis be at $s=s_1$ and the pair on the middle axis at $s=s_2$. From $G_2(s_1)>G_1(s_1)=0=G_2(s_2)$ and the monotonicity of $G_2$ we get $s_1<s_2$; since $l_1<l_2$, the pair on the middle axis is farther away in physical distance as well. ∎

## 7 The map of shapes

Which pairs are present can be read off in the plane of shapes. Divide by the middle axis and put

$$
x=\frac{l_1}{l_2},\qquad y=\frac{l_3}{l_2},\qquad 0<x\le1\le y
$$

Scaling the ellipsoid does not change its pattern of stationary points, so these two numbers determine the shape.

**Theorem 3.** Each of $C_1=0$, $S_1=0$, $C_2=0$ and $S_2=0$ is a single smooth curve y = y(x), defined for x in the following range. Here $\lambda_1,\dots,\lambda_4$ are the four axis ratios of Section 8.

| Curve | Range of x | As x grows, y | End at small x | End at x = 1 |
|:---------|:--------------|:---------|:-----------------------|:-------------|
| $C_1=0$ | $\lambda_1$ ≤ x ≤ 1 | increases | ($\lambda_1$, 1) | y = $\lambda_4$ |
| $S_1=0$ | $\lambda_2$ ≤ x ≤ 1 | increases | ($\lambda_2$, 1) | y = $\lambda_3$ |
| $C_2=0$ | 0 < x ≤ 1 | decreases | y → 8 as x → 0 | y = $\lambda_4$ |
| $S_2=0$ | 0 < x ≤ 1 | decreases | y tends to a value ≤ 5 as x → 0 | y = $\lambda_3$ |

In the region 0 < x < 1 < y only $C_1=0$ and $S_2=0$ meet, and they cross at exactly one point. There are 5 stationary points exactly in the open region between these two curves that spreads from the crossing point to the edge x = 1.

*Proof.* In (9) the two ratios in $W_1$ are 1/x and y/x, and those in $W_2$ are x and y. So $C_1,S_1,C_2,S_2$ are all strictly decreasing in y. In x, $C_1$ and $S_1$ are strictly increasing, $C_2$ and $S_2$ strictly decreasing. As y → ∞, $W_1$ and $W_2$ tend to 0 for t < 1, so $C_i\to-\frac13$ and $S_i\to-\frac12$.

Hence on a line of fixed x (a horizontal line in Figure 3) each of the four quantities vanishes for at most one y. If its value at y = 1 is positive there is exactly one such y; if it is 0, then y = 1 is the one; if it is negative there is none. At y = 1 the middle axis equals the longest, so $C_2>S_2>0$ by Lemma 4, and the curves $C_2=0$ and $S_2=0$ are defined for all 0 < x ≤ 1. At y = 1, $C_1$ and $S_1$ change sign at the axis ratios $\lambda_1$ and $\lambda_2$ of Section 8, so their curves are defined for x ≥ $\lambda_1$ and x ≥ $\lambda_2$ respectively. The expressions (9) can be differentiated inside the integral any number of times with respect to the axis ratios (on bounded closed intervals of positive axis ratios the denominators in $W_i$ are uniformly positive). For 0 < t < 1 the partial derivatives of $W_1$ and $W_2$ in y are both negative, and those in x are positive and negative respectively; these signs survive the integration. So, by the implicit function theorem, the curves are smooth, and the signs of the partial derivatives decide the direction in which they slope. As x → 0, for t > 0, $W_2\to1/\bigl(t\sqrt{t^2+y^2(1-t^2)}\bigr)$. For y ≥ 1 we have $t^2W_2\le t$, so the limit may be taken inside the integral, and $C_2+\frac13\to3\int_0^1\frac{t\,dt}{\sqrt{t^2+y^2(1-t^2)}}=\frac3{1+y}$. The right-hand side is strictly decreasing in y and equals $\frac13$ at y = 8, so the curve $C_2=0$ tends to y = 8. On the curve $S_2=0$ we have $\frac12<C_2+\frac13<\frac3{1+y}$, hence y < 5. Since y grows as x decreases, it tends to a value at most 5 as x → 0.

For 0 < x < 1 we have $C_i>S_i$ and $G_1<G_2$. So, at the same x, $S_1=0$ lies to the left of $C_1=0$, $S_2=0$ to the left of $C_2=0$, $C_1=0$ to the left of $C_2=0$, and $S_1=0$ to the left of $S_2=0$ (as in Figure 3, "left" means smaller y). Therefore only $C_1=0$ and $S_2=0$ can meet. At x = $\lambda_1$ the curve $C_1=0$ is at y = 1 and $S_2=0$ is to the right of it. At x = 1, by Section 8, $C_1=0$ is at y = $\lambda_4$ and $S_2=0$ at y = $\lambda_3<\lambda_4$. One of the curves increases and the other decreases, so they cross exactly once. Since $C_2>C_1$ and $S_1<S_2$, both pairs are present if and only if $C_1>0>S_2$. If $x_*$ is the x-coordinate of the crossing point, this is the region $x_*<x<1$ to the right of $S_2=0$ and to the left of $C_1=0$. At the crossing point itself $C_1=0=S_2$, and the only interior stationary point is the degenerate centre. ∎

![](p6en_fig3_map.pdf){width=88%}

**Figure 3.** The map of shapes. The numbers are the numbers of stationary points. The left edge (y = 1) and the top edge (x = 1) are the spheroids, and the ends of the curves are the four axis ratios of Section 8. The crossing point is approximately (x, y) ≈ (0.6185, 2.868). As x → 0 the curve $C_2=0$ tends to y = 8. The figure and the value of the crossing point come from floating-point computation; they are approximate and are not used in the proofs.

**Three examples.** For the semi-axes ($l_1,l_2,l_3$) the following can be checked by hand.

*Five points: (19/20, 1, 3).* First take (1, 1, 3). In the notation of Section 8, $Z(3)=\frac98\bigl(1-\frac{\arctan\sqrt8}{\sqrt8}\bigr)<\frac34$, because $\arctan\sqrt8$ > π/3 > 1 and $\sqrt8$ < 3. By (13), $C_1+\frac13=\frac32(1-Z)>\frac38$, and by (14), $S_2+\frac12=\frac{2\cdot3+1}{(3+1)^2}=\frac7{16}$. When x is lowered from 1 to 19/20, each of the two brackets in $W_1$ grows at most by the factor $x^{-2}$, and one bracket in $W_2$ shrinks at most by the factor $x^2$. Hence

$$
C_1+\tfrac13>\bigl(\tfrac{19}{20}\bigr)^2\tfrac38>\tfrac13,\qquad S_2+\tfrac12\le\tfrac{20}{19}\cdot\tfrac7{16}<\tfrac12 .
$$

If $C_1>0>S_2$, then $S_1<S_2<0$ and $C_2>C_1>0$, so both pairs are present.

*Three points: (1/2, 1, 33/32).* For (1/2, 1, 1), $C_1+\frac13=\int_0^1\frac{dt}{1-\frac34t^2}-1>\frac14+\frac9{80}=\frac{29}{80}$. When y is raised to 33/32, $W_1$ keeps at least the fraction 32/33, so $C_1+\frac13>\frac{32}{33}\cdot\frac{29}{80}>\frac13$. Since 1/2 < $\lambda_2$, we have $S_1<0$ at y = 1, and $S_1$ decreases with y; so $S_1<0$ here too, and there is a pair on the shortest axis. For x < 1 the curve $S_2=0$ lies at y > $\lambda_3$, so for y < $\lambda_3$ we have $S_2>0$ and there is no pair on the middle axis.

*One point: (1/4, 1, 2).* Since 1/4 < $\lambda_1$, $C_1<0$ for the same reason; since 2 < $\lambda_3$, $S_2>0$. Only the centre is stationary.

The inequalities $\frac13<\lambda_1$ and $\frac12<\lambda_2$ used here are proved at the end of Section 8. ∎

## 8 Spheroids

When two semi-axes are equal we write them as 1, 1, λ. The shape is oblate for λ < 1 and prolate for λ > 1.

**Theorem 4.** There are four axis ratios $\lambda_1<\lambda_2<1<\lambda_3<\lambda_4$, and the stationary points are as in the following table.

| Axis ratio | Type of the centre | Stationary points besides the centre |
|:------------------------|:----------------------|:-----------------------------------|
| 0 < λ < $\lambda_1$ | saddle, index 1 | none |
| λ = $\lambda_1$ | degenerate saddle | none |
| $\lambda_1$ < λ < $\lambda_2$ | minimum | a pair on the axis of rotation; saddles of index 1 |
| $\lambda_2$ ≤ λ ≤ $\lambda_3$ | minimum | none |
| $\lambda_3$ < λ < $\lambda_4$ | minimum | a circle in the equatorial plane; flat along the circle, descent in the radial direction, ascent in the axial direction |
| λ = $\lambda_4$ | degenerate saddle | none |
| $\lambda_4$ < λ | saddle, index 2 | none |

The four axis ratios are the unique roots of the following equations.

$$
\begin{aligned}
&Z(\lambda_1)=\tfrac19\ (\lambda_1<1),\qquad 3\lambda_2^2\bigl(\lambda_2^2-1-\log\lambda_2^2\bigr)=(\lambda_2^2-1)^2\ (\lambda_2<1),\\
&\lambda_3=1+\sqrt2,\qquad Z(\lambda_4)=\tfrac79\ (\lambda_4>1).
\end{aligned}
\tag{10}
$$

Here

$$
Z(\lambda)=\int_0^1\frac{\lambda^2t^2}{1+(\lambda^2-1)t^2}\,dt=\frac{\lambda^2}{\lambda^2-1}\bigl(1-I(\lambda)\bigr),
\tag{11}
$$

where I(λ) is $\arctan\sqrt{\lambda^2-1}/\sqrt{\lambda^2-1}$ for λ > 1 and $\mathrm{artanh}\sqrt{1-\lambda^2}/\sqrt{1-\lambda^2}$ for λ < 1. At λ = 1 we read these by continuous extension: I(1) = 1 and Z(1) = 1/3. Approximate values are $\lambda_1$ ≈ 0.339347, $\lambda_2$ ≈ 0.595813 and $\lambda_4$ ≈ 5.775962.

*Proof.* For λ ≠ 1, by the corollary of Lemma 2, a stationary point lies on the axis of rotation or in the equatorial plane. In the equatorial plane F is invariant under rotation, so it suffices to look at one axis. Let z be the index of the axis of rotation and e that of an equatorial axis. Then

$$
W_z(t)=\frac{\lambda^2}{1+(\lambda^2-1)t^2},\qquad W_e(t)=\frac1{\sqrt{1+(\lambda^2-1)(1-t^2)}} .
\tag{12}
$$

For 0 < t < 1, $W_z$ is strictly increasing in λ and $W_e$ strictly decreasing. From (9) and $2\int t^2W_e+\int t^2W_z=1$ we get

$$
C_z=3Z-\tfrac13,\qquad C_e=\tfrac32(1-Z)-\tfrac13 .
\tag{13}
$$

Z increases strictly from 0 to 1 with λ, so $C_z=0$ is equivalent to Z = 1/9 and $C_e=0$ to Z = 7/9, with one root each. At λ = 1 we have Z = 1/3, so $\lambda_1<1<\lambda_4$.

At the surface, integration with the substitutions $u=t^2$ and $u=1-t^2$ gives

$$
S_z=\frac{3\lambda^2}2\cdot\frac{\lambda^2-1-\log\lambda^2}{(\lambda^2-1)^2}-\frac12,\qquad S_e=\frac{2\lambda+1}{(\lambda+1)^2}-\frac12 .
\tag{14}
$$

At λ = 1 both are 1/4 by continuous extension. As λ → 0, $S_z\to-\frac12$, so $S_z=0$ has a single root $\lambda_2$ in 0 < λ < 1. The equation in (10), with the denominator cleared, also holds at λ = 1, but that root is spurious. $S_e=0$ is $\lambda^2-2\lambda-1=0$, with the positive root $1+\sqrt2$.

$C_z>S_z$ and the monotonicity in λ give $\lambda_1<\lambda_2$; $C_e>S_e$ gives $\lambda_3<\lambda_4$. By (8), there is a pair on the axis of rotation if and only if $\lambda_1<\lambda<\lambda_2$, and there are stationary points in the equatorial plane other than the centre if and only if $\lambda_3<\lambda<\lambda_4$. For the sphere G(0) = 2/3 and G(1) = 1/4 in every direction, and since G decreases it is positive on the whole of [0, 1]. F increases all the way outwards from the centre, so the centre is the only stationary point, and it is a nondegenerate global minimum.

The types follow by the same computation as in Theorem 2. The Hessian at the centre is diag($C_e,C_e,C_z$). At $\lambda_1$, $C_z=0$; F descends to fourth order along the axis of rotation and ascends in the equatorial directions. At $\lambda_4$, $C_e=0$; F descends to fourth order in the equatorial directions and ascends along the axis of rotation. On the equatorial circle the gradient is 0 along the whole circle, so the eigenvalue in the direction of the circle is 0; in the radial direction it is $2sG_e'(s)<0$, and in the axial direction $(\lambda^2-1)M>0$. ∎

**Bounds by hand.** We prove $\lambda_1>\frac13$ and $\lambda_2>\frac12$, used in Section 7.

*$\lambda_1$ > 1/3.* At λ = 1/3 we have Z = (I − 1)/8 with $I=\frac3{\sqrt2}\log(1+\sqrt2)$. Put $u=\sqrt2-1$; then $\log(1+\sqrt2)=2\,\mathrm{artanh}\,u$. In the series $\mathrm{artanh}\,u=u+\frac{u^3}3+\frac{u^5}5+\cdots$ replace every denominator from the third order on by 3; this gives $\mathrm{artanh}\,u<u+\frac{u^3}{3(1-u^2)}$. Since $1-u^2=2u$, the right-hand side is $u+\frac{u^2}6$, and $\log(1+\sqrt2)<2u+\frac{u^2}3=\frac{4\sqrt2}3-1$. Hence $I=\frac3{\sqrt2}\log(1+\sqrt2)<4-\dfrac{3}{\sqrt2}$. From $27^2>2\cdot19^2$ we have $\dfrac3{\sqrt2}>\dfrac{19}9$, so $I<\dfrac{17}9$ and Z < 1/9.

*$\lambda_2$ > 1/2.* At λ = 1/2 we have $S_z+\frac12=\frac23\bigl(\log4-\frac34\bigr)$, and log 4 < 3/2 (because $e^3>16$) gives $S_z<0$. ∎

![](p6en_fig4_spheroid.pdf){width=88%}

**Figure 4.** Positions of the stationary points of spheroids. Vertical: the position as a fraction of the distance from the centre to the surface. The thick line marks the range where the centre is a minimum, the dashed lines the ranges where it is a saddle. The horizontal scale is logarithmic. The figure comes from floating-point computation; it is approximate and is not used in the proofs.

**From three axes to spheroids.** Fix y with $\lambda_3<y<\lambda_4$ and let x approach 1. By Theorem 3 both pairs are present when x is close enough to 1. $G_i$ is continuous in the axis ratios and s, and the limiting equation $G_e(s)=0$ has a single root, so the two pairs approach the same radius. At x = 1 the whole circle of that radius becomes stationary. In this way the 5 stationary points connect with "the centre and a circle" of the spheroid. If y is fixed at $\lambda_3$, then for x < 1 near 1 only the pair on the shortest axis is present, and it leaves through the surface as x → 1. If y is fixed at $\lambda_4$, only the pair on the middle axis is present, and it gathers at the centre as x → 1. In both cases no circle appears in the interior at x = 1.

**At the surface.** Fix a shape with $S_i=0$. Then the pair is not in the interior; the gradient, seen from inside, vanishes at the two ends of that axis. It dies out slowly on the way to the surface. Carrying out the integration,

$$
B(s)=\frac12-\frac{1-s}{2s}\Bigl(\frac{\mathrm{artanh}\sqrt s}{\sqrt s}-1\Bigr)
$$

Since $\sqrt{1-s+st^2}\ge t$, $A_i'(s)$ is bounded up to s = 1, and as δ = 1 − s → 0 we get $G_i(s)=\frac\delta4\log\frac1\delta+O(\delta)$.

## 9 Comparison with the squared angle

We compare the case where the three semi-axes are all different. The coordinates (y, z) of shapes in Paper III correspond to (x, y) here.

| | θ² (Paper III) | −log cos θ (this paper) |
|:-----------------|:------------------------------|:------------------------------|
| possible numbers | 1, 3, 5 | 1, 3, 5 |
| places besides the centre | at most one pair each on the shortest and middle axes | at most one pair each on the shortest and middle axes |
| shapes covered | the rectangle 5/16 ≤ x ≤ 1, 1 ≤ y ≤ 6 | all |
| proof | includes computer-assisted proof | by hand only |

What the two have in common is the possible numbers and the axes on which the pairs appear. The thresholds lie in different places, so **one and the same ellipsoid can have different numbers of stationary points under the two measures.** For example, at (x, y) = (0.32, 2.31), the table in Section 3 of Paper III gives one pair on the middle axis for θ², 3 stationary points in all. For −log cos θ, x < 1/3 < $\lambda_1$ gives $C_1<0$ and y < $\lambda_3$ gives $S_2>0$, so there is only the centre, 1 point.

The way the pairs come and go differs as well. In Paper III, when the longest and middle axes were kept fixed and the shortest was made shorter, the pair on the middle axis could vanish and then appear again. For −log cos θ both $C_2$ and $S_2$ decrease with x, so the values of x for which the middle axis carries a pair form a single interval, and a pair that has vanished does not return.

This paper does not explain why the numbers and the axes agree to this extent. The two quantities are different, and neither result follows from the other.

What made a proof by hand possible is that the logarithm turns the division into a subtraction, so that formula (1) is available. Rotating the point and the variable of integration together, and dividing the radial derivative on an axis by the radius, were already used in Paper III; but the signs needed there were verified by computer. With the logarithm the entropy term depends only on |q|, so it drops out under the rotation, and the question of direction is settled by the distance term alone. On the axes $A_i$ decreases and B increases, so the difference decreases from one end to the other. For θ² this step of turning a division into a subtraction is not available, and the present proof of the signs cannot be carried over as it stands.

Even so, it was the earlier papers that taught us what to prove: the pairs on the axes, the equatorial circle, the four thresholds, and that there is nothing else. These are what Papers I and III found, over a long time.

## 10 Relation to earlier work

To the author's knowledge, no earlier work counting the stationary points of this quantity inside an ellipsoid has been found. The search was limited, and this is not a claim that none exists.

**−log cos θ.** For a direction x from the origin and a normal n, optimal transport with the cost −log⟨n, x⟩ has been used for constructing convex bodies with prescribed curvature (Oliker [4], Bertrand [5]). Since the angle θ is the same, the function is the same as ours. There, however, the point (the origin) is fixed and the convex body is sought; here the convex body is fixed and the point moves.

**The entropy of convex bodies.** The mean, uniform in the direction of the normal, of the logarithm of the distance from an interior point to the tangent plane (the h of Section 1) has been used in the study of the Gauss curvature flow. For centrally symmetric convex bodies this begins with Firey [7]. Guan and Ni [8] defined the entropy of a convex body as the supremum of this mean when the point moves in the interior, and showed that the supremum is attained at a unique point, which lies in the interior. Andrews, Guan and Ni [9] extended this to a family of powers. Our quantity also contains the logarithm of the distance to the surface point (the r of Section 1), and its weight is not the uniform measure on the sphere but the volume of the cones. That is why the stationary point need not be unique.

**Logarithmic potential.** U is the logarithmic potential of the uniform ellipsoid with its sign changed, divided by the volume. Sakata [10] studies the stationary points of potentials given by powers and by the logarithm of the distance, for general bodies including convex ones. That the logarithmic potential of an ellipse in the plane is a quadratic polynomial inside the ellipse has long been known (see Carrillo et al. [11] and the references there); a proof is included in Section 3 for the convenience of the reader. What is new here is the study of the quantity obtained by subtracting the relative entropy from it.

**The cone-volume measure.** Assigning a measure to the surface of a convex body by the volumes of cones is central to the logarithmic Minkowski problem (Böröczky et al. [12]). There the measure is given and the convex body is sought.

## 11 Scope and open problems

**What is shown.** For ellipses in the plane and for all three-dimensional ellipsoids, we have determined the places, the number and the types of the stationary points of the mean of −log cos θ weighted by the volume of the cones.

**What is not shown.**

- *Convex bodies other than ellipsoids.* A formula like the splitting of Lemma 1 can be written for general convex bodies, but this paper uses the fact that for ellipsoids the relative entropy term depends only on |q|. Conditions under which something similar holds for other convex bodies have not been examined.
- *Four and more dimensions.* Not treated.
- *The case of θ².* This paper gives no proof that would remove the computational assumptions from the result of Paper I on θ² for all axis ratios.
- *The flow.* The flow between the stationary points was studied for θ² in Paper IV [13]. For −log cos θ it has not been studied.

**Next problems.**

1. For three different axes, why do θ² and −log cos θ share the possible numbers and the axes on which the pairs appear? For which ways of measuring does this persist?
2. What is the largest possible number of stationary points for an ellipsoid in d dimensions whose semi-axes are all different?
3. Does the flow have the same form for −log cos θ? Can that be proved by hand?

## Process and AI disclosure

This research was carried out by one author and several AI systems with separate roles. The author posed the question, decided to change the way of measuring and to study what follows, and decided which results to adopt; the author is responsible for the content. Design, checking and audit were assigned to AIs in separate conversations. One AI makes, the author judges, and another AI checks. The author calls this way of working the AI-I-AI Verification Cycle.

- **Design** (ChatGPT Codex, GPT-6.3 Astra, OpenAI): proofs for spheroids and triaxial ellipsoids; a proof for the ellipse in the plane.
- **Checking** (Claude Code, Claude Opus 5.6, Anthropic): independent check of the proofs. Before opening the design documents it derived the main conclusions itself and recorded them.
- **Audit** (Claude, Claude Opus 5.6, Anthropic): discovery of the splitting and trial computations, audit of the proofs, a proof for the ellipse in the plane, and drafting of this manuscript.
- **Literature** (Perplexity): search for earlier work.

For the triaxial case the audit role wrote the outline of a separate proof before the design document existed, and kept it sealed. Design, checking and audit reached the same conclusion. The checking role, however, had already read the design document for spheroids, and so knew the choice of polar coordinates and the way the expression on the axes is divided. In the check for spheroids the definitions had been left out of the request by mistake, so the checking role saw the opening and the defining formulas of the design document before its own computation. For the ellipse in the plane the audit and design roles each wrote a proof without seeing the other's answer, and reached the same conclusion. The proof in the text is that of the audit role; formula (3) and the expression of the position of the pair in the original lengths are due to the design role. The checking role verified this proof from the text of the draft alone, without seeing the design role's proof or the separate proof written earlier by the audit role. The audit role also wrote the manuscript, so the audit is not independent of the manuscript.

For version 0.3 of the Japanese draft the checking role rederived the formulas and proofs from the draft and compared the figures with the text; the design role checked the agreement with the designs and the comparison with Paper III. The parts changed in version 0.4 were checked once more by the checking role, and one error found there was corrected. The content of the earlier work and the bibliographic data were covered by neither check; the audit role examined them. The example in which the numbers differ between the two measures (Section 9) was found by the design role. The draft was also read by Gemini (Google), Muse (Meta) and Copilot (Microsoft), which took no part in the design or the writing, and their comments were taken into account. The paper has not been externally refereed. This English version was translated from the approved Japanese text by the audit role and read by the design and checking roles.

AI systems are not authors.

## Data and code

Repository: <https://github.com/cotaxxxx/bg-triaxial-family>

| Item | commit |
|:-------------------------------|:---------------------------------------------|
| proof for spheroids | `6006d00a85babee8666ff39d8a6ae5b6cc8365cf` |
| its independent check | `67c6043284f90c760eaf53414e3f86d32deb1484` |
| proof for triaxial ellipsoids | `861566458820562664e0301a2e49aa4fdfe9ee26` |
| its independent check | `5e91d66cb5445f4b5cd05d3397a886ca11c295f9` |
| proof for the ellipse in the plane | `94f9163c42bf2e4ba0488368fa4f9a0e82884b56` |
| separate proof for the ellipse by the audit role | `9633515ec37667447a0cab34095acea56c981665` |
| review of draft v0.3 by the design role | `354040bd1b7d2f4e5efa72f384e150f6b021bf7b` |
| review of draft v0.3 by the checking role, including the plane case | `04e2b9e4005e8d29e5020bb3546b68e179a2889c` |
| check of the changes in draft v0.4 | `3e1bd59bb50223c37a19f0c6de7c42b0f146c7da` |

No computer calculation is used in the proofs. Only the figures and the approximate values come from floating-point computation.

## Acknowledgements

Paul Richard Halmos wrote that what one does, when trying to prove a theorem, is trial and error, experimentation and guesswork [15]. Jonathan Borwein and David Bailey showed that experiment with the computer can be a sound way of doing mathematics [14]. This work owes much to the thinking of all three, and the author records here his deep respect and gratitude.

The sign ∎ that closes the proofs in this paper is the one Halmos brought into mathematics.

Finally, to each of the AIs: thank you for working without a sabbath.

\begin{flushright}
Experimental Engineer\\
DAYBREAK project\\
Katsushi Furuta
\end{flushright}

## References

[1] K. Furuta, *Saddle pairs, a saddle circle, and nothing else: stationary points of an angle energy across all spheroid shapes*, Version v1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.24495446

[2] K. Furuta, *A Map of the Angle Energy on Triaxial Ellipsoids: Four Threshold Curves of Stationary Points, with Reproduction Code and an Interactive Viewer*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.24581453

[3] K. Furuta, *One, Three, Five, and Nothing Outside: Stationary Points of an Angle Energy on Triaxial Ellipsoids*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25695235

[4] V. Oliker, Embedding $S^n$ into $R^{n+1}$ with given integral Gauss curvature and optimal mass transport on $S^n$, *Adv. Math.* 213 (2007), 600–620. doi:\allowbreak{}10.1016/j.aim.2007.01.005

[5] J. Bertrand, Prescription of Gauss curvature using optimal mass transport, *Geom. Dedicata* 183 (2016), 81–99. doi:\allowbreak{}10.1007/s10711-016-0147-3

[6] K. Furuta, *The Sphere and Just One More: Spheroids Whose Centre Stays Stationary When the Density Is Tilted*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25729859

[7] W. J. Firey, Shapes of worn stones, *Mathematika* 21 (1974), 1–11. doi:\allowbreak{}10.1112/\allowbreak{}S0025579300005714

[8] P. Guan, L. Ni, Entropy and a convergence theorem for Gauss curvature flow in high dimension, *J. Eur. Math. Soc.* 19 (2017), 3735–3761. doi:\allowbreak{}10.4171/JEMS/752

[9] B. Andrews, P. Guan, L. Ni, Flow by powers of the Gauss curvature, *Adv. Math.* 299 (2016), 174–201. doi:\allowbreak{}10.1016/j.aim.2016.05.008

[10] S. Sakata, Stationary radial centers and characterization of convex polyhedrons, arXiv:1603.08324, 2016.

[11] J. A. Carrillo, J. Mateu, M. G. Mora, L. Rondi, L. Scardia, J. Verdera, The ellipse law: Kirchhoff meets dislocations, *Comm. Math. Phys.* 373 (2020), 507–524. doi:\allowbreak{}10.1007/s00220-019-03368-w

[12] K. J. Böröczky, E. Lutwak, D. Yang, G. Zhang, The logarithmic Minkowski problem, *J. Amer. Math. Soc.* 26 (2013), 831–852. doi:\allowbreak{}10.1090/S0894-0347-2012-00741-3

[13] K. Furuta, *What Stays and What Leaves: How Angle Energy Determines the Fate of Points in Triaxial Ellipsoids*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25728481

[14] J. Borwein, D. Bailey, *Mathematics by Experiment: Plausible Reasoning in the 21st Century*, A K Peters, Natick, MA, 2004.

[15] P. R. Halmos, *I Want to Be a Mathematician: An Automathography*, Springer-Verlag, New York, 1985.

\newpage

## Appendix. Title and abstract in Japanese

\begingroup\jafont\XeTeXlinebreaklocale "ja"\XeTeXlinebreakskip=0pt plus 1pt

**ほどける物差し**

**角度を対数で測ると、楕円体の停留点は手で数えられる**

楕円体の内部の点から表面を見回し、視線と表面の法線との角 θ を、関数 −log cos θ で測る。点を頂点として表面へ広がる細い錐の体積を重みにして、これを平均する。この量が点の場所とともにどう変わるかを調べ、平面の楕円と三次元の楕円体のすべてについて、停留点をすべて決める。

結果は次のとおりである。三本の軸の長さがすべて違う楕円体では、停留点は 1 個、3 個、5 個のいずれかで、どれも実際に起こる。一つは中心で、ほかは最短軸の上の一対と、中間軸の上の一対に限る。最長軸の上には中心のほかになく、軸から外れた所にもない。どの対があるかは、形の平面に引いた四本の曲線で決まる。二本の軸が等しい回転楕円体では、軸比によって、中心だけの場合、中心と回転軸の上の一対の場合、中心と赤道面の円の場合がある。境目の軸比の一つはちょうど $1+\sqrt2$ である。平面の楕円では、停留点の場所まで初等的な式で書け、境目は短軸と長軸の比 1/3 である。

証明はすべて手による。計算機を使った証明は含まない。要は、点の位置によらない定数を除くと、この平均が、楕円体の中の点までの距離の対数の平均から、錐の重みの相対エントロピーを引いた量になることである。角を θ² で測った論文 III でも、三本の軸がすべて違うとき、起こりうる個数は 1、3、5 で、中心のほかは最短軸と中間軸の一対ずつに限られていた。ただし、そこで扱えたのは決めた範囲の形で、証明には計算機を使った。同じ形でも、二つの測り方で個数が違うことがある。

\endgroup
