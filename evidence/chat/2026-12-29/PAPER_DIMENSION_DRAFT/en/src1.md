---
title: "Two More Points Each Time, Still One Island"
subtitle: "Stationary Points of Ellipsoids in Every Dimension, and the Shapes with the Most of Them"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "VERSIONPLACEHOLDER · 30 December 2026 · DOIPLACEHOLDER"
---

## Abstract

From a point inside an ellipsoid, look around at the surface, and measure the angle θ between the line of sight and the normal to the surface by the function −log cos θ. Average it, each direction being weighted by the volume of the thin cone that spreads from the point to the surface. An earlier paper determined all stationary points of this average for ellipses in the plane and ellipsoids in three dimensions. The present paper answers the same question in every dimension from two upwards.

For an ellipsoid in d dimensions whose d semi-axes all have different lengths, there are at most 2d − 1 stationary points. One is the centre; the others come in pairs on the axes. An axis carries at most one pair, and the longest axis carries no stationary point besides the centre. Off the axes there is none. Every odd number from 1 to 2d − 1 does occur. When the axes are numbered from the shortest, the axes with pairs always form an unbroken run, and every run that leaves out the longest axis can be realised. Each point of the pair on the i-th shortest axis is a saddle of index i, meaning that its Hessian matrix has exactly i negative eigenvalues. In a group of semi-axes of equal length, if there is a stationary point besides the centre, then a whole sphere, within the space spanned by the axes of the group, is stationary.

For there to be 2d − 1 points, the longest axis must be longer than a certain multiple of the second longest and shorter than a certain multiple of the shortest. In high dimensions both multiples grow like $d^{3/2}$. If the shapes whose semi-axes all have different lengths are seen, up to scaling and rotation, as the points of a map, the shapes with 2d − 1 stationary points form a single island: any one of them can be deformed little by little into any other while the number is kept. In three and more dimensions the shapes with 2m + 1 points form exactly d − m islands, so there is a single island only for the largest number.

All theorems are proved by hand; only the figures and the values called approximate come from floating-point computation. The average is the mean logarithm of a distance minus a relative entropy, up to a constant, and the key to the proof is a single integral formula, valid in every dimension, for the gradient of the distance term. The places, the numbers and the types are read off from that formula, one after another.

## 1 Introduction

**The question.** Place a point inside an ellipsoid and look around at the surface. In some places the line of sight falls along the normal, in others it is oblique. Averaging the obliqueness over all directions gives one number for each place of the point. As weight in the average we use the volume of the thin cone that spreads from the point to the surface: each direction counts for as much of the ellipsoid as its cone takes up. In the landscape formed by these numbers, where are the valley floors and the passes, that is, the stationary points, and how many are there?

The earlier paper *The Ruler That Untangles* [1] showed that the question can be solved by hand when the angle θ is measured by −log cos θ. When all semi-axes have different lengths, there are at most 3 stationary points for an ellipse in the plane and at most 5 for an ellipsoid in three dimensions: in the plane the centre and a pair on the short axis, in three dimensions the centre, a pair on the shortest axis and a pair on the middle axis. How many are there in four dimensions? In five? The earlier paper left this as a problem.

**The answer.** When all semi-axes have different lengths, the largest possible number of stationary points increases by exactly two with each additional dimension (Figure 1).

| Dimension d | 2 | 3 | 4 | 5 | general d |
|:--------------------------------------|:---:|:---:|:---:|:---:|:---:|
| largest number of stationary points | 3 | 5 | 7 | 9 | 2d − 1 |

**What dimension means here.** The dimension is the number of mutually perpendicular axes. The fourth axis is not time; it is a mere length, like the other three. Three-dimensional space has room for only three mutually perpendicular axes, so an ellipsoid in four dimensions cannot be seen. But it is handled in the same way. Stretch a ball along d mutually perpendicular directions, each by its own factor, and the result is an ellipsoid. Since it is only stretched, it has no dents and no bumps in any dimension. A point inside is given by d numbers in order, and distances are measured by the theorem of Pythagoras with d terms. Just as a building is represented by drawings, the cuts along two axes at a time can be drawn on paper. Each of them is an ordinary ellipse (Figure 2).

The answer, too, can be drawn completely, by marking points on d lines. With each new axis, the number of axes that can carry a pair grows by one. Only the longest axis, in every dimension, carries none. Figure 1 shows examples with the largest number; for other shapes some of the pairs, or all of them, are absent.

![](p7en_fig1_pairs.pdf){width=100%}

**Figure 1.** Examples with the largest number of stationary points. The axes of each ellipsoid are laid out as horizontal lines, the shortest at the top. On every line the distance from the centre to the end is taken as 1. The blue points are all one and the same point, the centre; the dotted vertical line is a reminder of this. The semi-axes are, from the left, (0.5, 1), (0.95, 1, 4), (0.94, 1, 1.07, 6.5) and (0.93, 0.98, 1.03, 1.08, 10). The positions are approximate values from floating-point computation and are not used in the proofs.

![](p7en_fig2_drawings.pdf){width=52%}

**Figure 2.** Drawings of an ellipsoid in eight dimensions: all the cuts of one ellipsoid by the planes through two of its axes. These are not 28 separate objects. The one at the lower left, for example, is the cut along axes 1 and 8. There are 28 ways to choose two axes. In this example the semi-axes run from 1 to 3.1 in steps of 0.3.

**Why it can be done by hand in every dimension.** Measured by the logarithm, the quantity splits in two, up to a constant that does not depend on the place of the point: the mean logarithm of the distance to the points of the ellipsoid, minus the relative entropy that expresses the uneven thickness of the cones. The entropy depends only on the relative displacement of the point from the centre, not on the shape of the ellipsoid. The shape influences the change under a motion of the point only through the distance term. So far everything is as in the earlier paper.

The earlier paper studied the distance term in three dimensions in polar coordinates around the point. It needed one formula for the question of direction and another for the axes. If this is carried over to four and more dimensions as it stands, a pointwise comparison no longer suffices on the axes. The present paper takes another road. The logarithm of the distance is first cast as a shadow on a single line, and the shadows are then gathered up again. In this way the gradient of the distance term becomes a single integral, of the same form in every dimension (Theorem 1). Directions, numbers and types can all be read off from this formula.

**One island.** If shapes are described by the ratios of their semi-axes, the set of all shapes becomes a map on which each point stands for one ellipsoid up to scaling and rotation. The semi-axes are always listed from the shortest to the longest. We consider shapes whose semi-axes all have different lengths. Colour the shapes that have the largest number of stationary points. Does the colour appear on several separate islands? If it did, one could not pass from one island to another without changing the number on the way. The answer is that in every dimension there is one island (Theorem 6). With each new dimension the largest number of stationary points grows by two, but the shapes with the largest number always form one connected set. For smaller numbers, in three and more dimensions, the shapes always fall into two or more separate islands, and their number is known exactly: the shapes with 2m + 1 points form d − m islands (Theorem 7, Figure 4).

**Plan.** Section 2 defines the quantity and splits it in two. Section 3 brings the distance term into a single formula. Section 4 confines the stationary points to the axes and counts them. Section 5 shows that all the numbers do occur. Section 6 treats semi-axes of equal length. Section 7 studies which shapes have 2d − 1 points, shows that they form a connected set, and determines the number of islands for the other numbers of points. Section 8 discusses earlier work, and Section 9 the scope and the open problems.

What is proved are the theorems, the proposition and the lemmas. The figures, and the values called approximate, come from floating-point computation.

## 2 The quantity, and how it splits in two

Let d ≥ 2. Let the semi-axes be $l_1,\dots,l_d>0$ and L = diag($l_1,\dots,l_d$); write an interior point as p = Lq ($|q|<1$) and a surface point as Lξ ($|\xi|=1$). Let $r=|q|$ and $s=r^2$. Put

@@1

Here θ is the angle between the line of sight from p to Lξ and the outward normal there, and 0 ≤ θ < π/2. We write ⟨·⟩ for the uniform mean over the unit sphere. With respect to the uniform measure on the unit sphere, k(ξ) is the density of the share of the volume of the ellipsoid that is taken by the thin cone from p to the surface around the point Lξ, and ⟨k⟩ = 1. The quantity studied is

@@2

Stationary points are counted in the open interior $|q|<1$. Since p and q correspond linearly, the number and the types of the stationary points are the same in either variable. Derivatives are taken in q. In the interior the integrand is smooth, so F is smooth. The index is the number of negative eigenvalues of the Hessian matrix, counted with multiplicity.

**Lemma 1.** Let Z be a uniform random point of the unit ball, and put $U(q)=\mathbb E\log|L(q-Z)|$ and $D=\langle k\log k\rangle$. Then

@@3

D depends only on r and not on the semi-axes. With $\xi_1$ the first coordinate of ξ,

@@4

At r = 0 this is read as a limit. B is continuous and strictly increasing on [0, 1], with B(0) = 1/d and B(1) = 1/(d − 1).

*Proof.* (1) is Lemma 1 of the earlier paper [1], whose proof does not depend on the dimension. Here are the main points. We have $-\log\cos\theta=\log|L(\xi-q)|-\log k+\log|L^{-1}\xi|$. If the points of the ball are arranged along the cones as Z = q + τ(ξ − q), the volume has the weight $d\,\tau^{d-1}k$, and the mean of log τ is −1/d. Hence $\langle k\log|L(\xi-q)|\rangle=U+\frac1d$. Since $\log|L^{-1}\xi|$ is even in ξ, the linear term of k drops out of the mean.

⟨k log k⟩ does not change when the sphere is rotated, so $D(r)=\langle(1-r\xi_1)\log(1-r\xi_1)\rangle$. From $\langle\xi_1\rangle=0$ we get $D'(r)=-\langle\xi_1\log(1-r\xi_1)\rangle$, and pairing $\pm\xi_1$ gives $\langle\xi_1\,\mathrm{artanh}(r\xi_1)\rangle$. The density of $\xi_1$ is proportional to $(1-t^2)^{(d-3)/2}$, and $t(1-t^2)^{(d-3)/2}$ is the derivative of $-(1-t^2)^{(d-1)/2}/(d-1)$. Integration by parts gives (2). For almost every ξ we have $0<\xi_1^2<1$, so the expression averaged in (2) increases strictly with s and is at most 1; this gives the monotonicity and the continuity. From $\langle\xi_1^2\rangle=1/d$ we get B(0) = 1/d, and at s = 1 the expression is 1, so B(1) = 1/(d − 1). ∎

D is the relative entropy of the cone volume measure seen from p with respect to the cone volume measure seen from the centre.

## 3 The distance term in a single formula

The formulas below contain an integral over an auxiliary variable τ that runs from 0 to ∞. Two quantities appear in them. P(τ) is a weight determined by the semi-axes alone. $x_\tau(q)$ expresses the place of the point: it is 0 at the centre and grows outwards. Put

@@5

For τ ≥ 0 we have 0 ≤ $x_\tau$ ≤ r².

**Theorem 1.** For every d ≥ 2 and $|q|<1$ we have $\partial_iU=q_i\,c_i(q)$, where

@@6

Consequently

@@7

Integrating (3) with respect to q, we can write F itself as well:

@@8

The proof has three steps.

**First step: on a single line.** Let X be the first coordinate of Z, and put $J(y)=\mathbb E\log|y-X|$. Since J is even, it suffices to consider y ≥ 0. For $|y|<1$,

@@9

*The case d = 2.* The density of X is $\frac2\pi\sqrt{1-x^2}$. With x = cos φ the weight becomes $\frac1\pi(1-\cos2\varphi)\,d\varphi$ (0 < φ < π). If y = cos α (0 ≤ y ≤ 1), then

@@10

and if y > 1, then $y-\cos\varphi=|1-ue^{i\varphi}|^2/(2u)$ with $u=y-\sqrt{y^2-1}$. Insert the expansion $\log|1-\rho e^{i\varphi}|=-\sum_{m\ge1}\rho^m\cos(m\varphi)/m$. In the integral against the weight only the constant and the term with m = 2 survive (use $\cos2\alpha=2y^2-1$). In the first case one computes with ρ < 1 and lets ρ → 1; for ρ ≥ 1/2 we have $\sqrt2\,|\sin(\varphi/2)|\le|1-\rho e^{i\varphi}|\le2$, so the logarithm is dominated by an integrable function independent of ρ. The result is

@@11

with derivative 2y inside and 2u outside. At y = 1 both the value and the derivative match.

For the disc of radius $\sqrt v$, the derivative divided by y is

@@12

At y = 0 the quotient is read as a limit. With s = y², both can be written as

@@13

*The case d > 2.* Keep the first two coordinates of Z and fix the other d − 2 coordinates Z′. What remains is a uniform point of a disc whose radius squared is V = 1 − |Z′|². With β = d/2 − 1, the density of V is $\beta(\beta+1)\,v(1-v)^{\beta-1}$: the area of the disc is proportional to v, and the distribution of |Z′|² contributes $(1-v)^{\beta-1}$. For each disc the derivative is at most $2/\sqrt v$ in absolute value, and $\mathbb E\,V^{-1/2}<\infty$, so we may differentiate inside the mean. Averaging (7) and interchanging the integrals gives

@@14

Since 2(β + 1) = d, this is (6).

**Second step: gathering the shadows.** Let N be a uniform direction on the sphere, independent of Z. For every vector b ≠ 0 we have $\mathbb E\log|N\cdot b|=\log|b|+\text{const}$, where the constant is finite and depends only on d. Apply this to b = L(q − Z). The shadow in the direction N is N·L(q − Z) = LN·(q − Z). Put w = LN/|LN|. Then w·Z has the same distribution as X, so

@@15

The constant here does not depend on q, and $\mathbb E_N$ is the mean over the direction N. The two means may be interchanged because $\mathbb E\bigl|\log|N\cdot L(q-Z)|\bigr|\le\mathbb E\bigl|\log|L(q-Z)|\bigr|+\mathbb E\bigl|\log|N\cdot e_1|\bigr|<\infty$. Since J′ is bounded, we may differentiate inside the mean, and (6) gives

@@16

**Third step: carrying out the mean over directions.** What remains in (9) is a mean over the direction w. It can be computed once w is rewritten as the direction of a normally distributed vector. First we expand H in a series. We use the notation $(a)_m=a(a+1)\cdots(a+m-1)$. Since $\int_0^1(1-t^2)^mdt=m!/(\frac32)_m$, expanding (6) in powers of s gives

@@17

Let $g=(g_1,\dots,g_d)$ have independent normally distributed components, $g_j$ with mean 0 and variance $l_j^2$. Then g/|g| has the same distribution as w. Using $|g|^{-2m-2}=\frac1{m!}\int_0^\infty t^me^{-t|g|^2}dt$ we get

@@18

The order may be interchanged, because integrating the absolute value first in t gives $|g_i|\,|g\cdot q|^{2m+1}/|g|^{2m+2}\le r^{2m+1}$. Averaging with the factor $e^{-t|g|^2}$ is the same as multiplying by $\prod_j(1+2tl_j^2)^{-1/2}$ and averaging with the variances replaced by $\sigma_j^2=l_j^2/(1+2tl_j^2)$. The covariance of $g_i$ and $g\cdot q$ is then $\sigma_i^2q_i$, and the variance of $g\cdot q$ is $\sum_j\sigma_j^2q_j^2$; so by the moments of the normal distribution the mean after the replacement is

@@19

With τ = 2t we have

@@20

and, together with $2^mt^m=\tau^m$, we obtain

@@21

When this is inserted into the expansion of (9), $(\frac32)_m$ cancels, and the remaining sum is the binomial series

@@22

Since |w·q| ≤ r < 1 and $x_\tau$ ≤ r² < 1, all the series converge absolutely and uniformly, and $\frac{l_i^2}{1+\tau l_i^2}P(\tau)$ is integrable; so sum and integral may be interchanged. This gives (3). Combining it with (1) and (2) gives (4). As for (5), its derivative in q is (4), and the two sides agree at q = 0. ∎

For d = 2 the exponent of $(1-x_\tau)$ is 0, and $c_i$ does not depend on the point. U is then a quadratic polynomial, and we are back at the result of the earlier paper for the plane.
