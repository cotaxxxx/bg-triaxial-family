---
title: "The Ruler That Untangles"
subtitle: "Measure the Angle by a Logarithm, and the Stationary Points of an Ellipsoid Can Be Counted by Hand"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "VERSIONPLACEHOLDER · 29 December 2026 · DOIPLACEHOLDER"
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

@@1

After averaging, and apart from a constant that does not depend on the place of the point, the first term becomes a matter of distances and the second a matter of the thickness of cones. When the point is moved away from the centre, the cones on the near side become thinner and those on the far side thicker (Figure 1(b)). The size of this unevenness is the relative entropy. It depends only on the relative displacement, the distance from the centre to the surface in the direction of the point being taken as 1; it depends neither on the direction nor on the shape of the ellipsoid. The shape influences the change under a motion of the point only through the distance term. Along an axis, going outwards from the centre, both terms increase, and F is their difference. Divide their rates of increase by the relative displacement and compare: in three dimensions the quotient for the distance decreases outwards, while that for the entropy increases (in the plane the quotient for the distance is constant). So on each half of an axis the two can balance in at most one place.

![](p6en_fig1_definition.pdf){width=100%}

**Figure 1.** (a) The distance r from the point to a point of the surface, the distance h to the tangent plane, and the angle θ. (b) The body is divided into cones that have equal volumes when seen from the centre, and is then viewed from a displaced point. The darker a cone, the more it has thickened. Schematic cross-sections.

**From experiment to proof.** This series has been carried out in the spirit of experimental mathematics: try things on a computer, form conjectures from what appears, doubt them, and prove what deserves a proof [14]. The present paper, too, began with a trial computation with the ruler changed. For spheroids four axis ratios appeared at which the pattern of stationary points changes. One of them read as about 2.5. When it was proved, it turned out to be exactly $1+\sqrt2=2.414\ldots$. At this borderline shape the gradient dies out very slowly on the way to the surface (Section 8), and this is why the trial reading was off. The experiment told us what to prove; the proof decided the answer. We therefore keep the border between experiment and proof clearly marked. What is proved are the theorems and lemmas. The figures, and the values called approximate, belong to the side of experiment.

**Plan.** Section 2 splits the quantity in two. Section 3 solves the ellipse in the plane, where everything fits into one-line formulas. Sections 4 to 6 treat triaxial ellipsoids, and Section 7 draws the map of shapes. Section 8 treats spheroids, the case of two equal axes. Section 9 compares the result with the case of θ².

## 2 The quantity, and how it splits in two

Let d be the dimension; we treat d = 2 (ellipses) and d = 3 (ellipsoids) together. Let the semi-axes be $l_1,\dots,l_d>0$ and L = diag($l_1,\dots,l_d$); write an interior point as p = Lq (|q| < 1) and a surface point as Lξ (|ξ| = 1). The r and h of Section 1 (distances) are not used from here on, except where Section 10 says so. From now on $r=|q|$ and $h=1-r^2$. Put

@@2

Here θ is the angle between the line of sight from p to Lξ and the outward normal $L^{-1}\xi/|L^{-1}\xi|$ there, and 0 ≤ θ < π/2. We write ⟨·⟩ for the uniform mean over the unit sphere (the unit circle for d = 2). If the inside of the cones with apex p is written as L(q + τ(ξ−q)) with 0 ≤ τ ≤ 1, the volume element is proportional to $\tau^{d-1}k$. So k is the density of the share of the whole volume that is taken by the thin cone in the direction ξ, and ⟨k⟩ = 1. The quantity studied is

@@3

Stationary points are counted in the open interior |q| < 1. Since p and q correspond linearly, the number and the types of the stationary points are the same in either variable. Derivatives below are taken in q.

**Lemma 1 (splitting).** Let K be the ellipsoid (the ellipse for d = 2) and |K| its volume, and put

@@4

Then

@@5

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
@@6
4. For t = 1 (the circle), the centre alone. The centre is a nondegenerate global minimum.

Formula (2) is the position on the short axis as a fraction, the distance from the centre to the edge being 1. In the original lengths the pair lies at the distance $\frac12\sqrt{(3l_1-l_2)(l_1+l_2)}$ from the centre.

In the plane F itself can be written with elementary functions. With $\eta=\sqrt{1-r^2}$,

@@7

The first term is the value at the centre, the logarithm of the square of the ratio of the arithmetic to the geometric mean of the two semi-axes; it is 0 for the circle. The second term is the distance term, and the bracket is the relative entropy.

*Proof.* **The distance term.** We show that U is a quadratic polynomial in q. Write the points of K as L(q − ℓn) with |n| = 1; ℓ runs from 0 to $R=v+\sqrt{h+v^2}$, where v = q·n and h = 1 − r². The distance is ℓ|Ln|, so $\int_0^R\ell\log(\ell|Ln|)\,d\ell=\frac12R^2\log|Ln|+(\text{a function of }R\text{ alone})$. In the mean over the unit disk this is multiplied by 2, which gives $R^2\log|Ln|$. The mean of the function of R alone depends only on r. Pairing n with −n, we may replace R² by h + 2v².

Let n = (cos ψ, sin ψ), with the first coordinate along the short axis. With $\kappa=(l_1-l_2)/(l_1+l_2)$ we have $|Ln|=\frac{l_1+l_2}2\,|1+\kappa e^{2i\psi}|$, and therefore

@@8

For q = r(cos α, sin α) we have h + 2v² = 1 + r² cos 2(ψ−α), so only the constant and the term m = 1 survive in the mean, and ⟨(h+2v²) log|Ln|⟩ = $\log\frac{l_1+l_2}2+\frac\kappa2r^2\cos2\alpha$. The remaining function of r alone is found from the circle ($l_1=l_2=1$). The mean of $\log|r-\rho e^{i\psi}|$ over the circle of radius ρ is log max(r, ρ) if ρ ≠ r: take out the larger of the two, and the remaining logarithm has mean 0 by the same expansion as above. Hence the mean over the unit disk is $2\int_0^1\rho\log\max(r,\rho)\,d\rho=\frac{r^2-1}2$. Altogether

@@9

**The entropy term.** Put $r=2b/(1+b^2)$ with 0 ≤ b < 1. Then $1-r\cos\varphi=|1-be^{i\varphi}|^2/(1+b^2)$. Inserting $\log|1-be^{i\varphi}|^2=-2\sum b^m\cos m\varphi/m$ into $D'(r)=-\langle\cos\varphi\log(1-r\cos\varphi)\rangle$ gives $D'(r)=b$. Since $b=r/(1+\sqrt{1-r^2})$, with s = r² we have

@@10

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

@@11

$M_{ij}$ is continuous and positive on the closed ball, including the places where $q_iq_j=0$.

*Proof.* The left-hand side is the derivative under a rotation of q in the (i, j) plane. D depends only on |q|, so only U needs to be considered. If the variable of integration in the ball is rotated together with q, the derivative of log|L(q−z)| is $(l_j^2-l_i^2)w_iw_j/|Lw|^2$ with w = q − z. This is a bounded function of the direction of w alone.

Write z = q − ℓn; ℓ runs from 0 to $v+\sqrt{h+v^2}$ (v = q·n, h = 1 − |q|²), and the integration over ℓ produces $(v+\sqrt{h+v^2})^3$. Averaging over n and −n we obtain

@@12

The function f is convex. Indeed,

@@13

|Ln| does not change when the signs of $n_i$ and $n_j$ are changed. We therefore average over the four independent choices of the two signs. With $c=\sum_{m\ne i,j}q_mn_m$, using the fundamental theorem of calculus twice,

@@14

Hence (6) holds with

@@15

For positivity and continuity we treat the interior and the boundary separately.

- *Interior (|q| < 1, h > 0).* $f''$ is continuous and always positive. So $M_{ij}$ is continuous and positive.
- *Boundary (|q| = 1, h = 0).* Here $f''(v)=24|v|$. Since q ≠ 0, for almost every n the linear expression $c+\mu q_in_i+\nu q_jn_j$ inserted into $f''$ is not identically 0 as an expression in μ and ν. So the double integral is positive, and so is $M_{ij}$.
- *From the interior to the boundary.* $f''$ is continuous as a function of h ≥ 0 and v; at h = v = 0 it tends to 0 because $0\le f''\le24\sqrt{h+v^2}$. The integrand is uniformly bounded, so $M_{ij}$ is continuous on the closed ball. ∎

**Corollary.** If $q_i$ and $q_j$ are both nonzero at a stationary point, then $l_i=l_j$. In particular, if the three semi-axes are all different, every stationary point lies on one of the three axes.
