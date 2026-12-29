---
title: "The Way Back to the Ball"
subtitle: "Once a Pair of Stationary Points of an Ellipsoid Vanishes, It Never Returns"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "Version 1.0 · 30 December 2026 · doi:10.5281/zenodo.25768527"
---

## What this paper shows

A long, thin ellipsoid returns little by little to a ball, without changing its volume. On the way, how do the stationary points inside it move? (Give each interior point a number, the average obliqueness of the lines of sight from it to the surface. The stationary points are the valley floors and passes of the landscape formed by these numbers.)

\begin{center}\includegraphics[width=0.66\linewidth]{wb_en_fig0_story.pdf}\end{center}

**Figure 1.** Time runs from left to right. The upper row shows the shape from the side, the lower row the section perpendicular to the longest axis (drawn to the same size, so that it is easy to see). The marks are the stationary points, and the numbers below count them. In the fourth picture the pair on the shortest axis lies just inside the surface. The computation starts from the shape whose semi-axes are in the ratio 1 : 1.4 : 60. The figure is an illustration from floating-point computation and is not used in the proofs.

In three or more dimensions, suppose that all semi-axes have different lengths.

1. The stationary points other than the centre are born at the centre, two at a time. They move outwards, measured as a fraction of the way to the surface, then leave through the surface and vanish. In the text, two points born together are called a "pair".
2. Follow the whole way, including its past. On every axis but the longest, a pair is born exactly once and leaves exactly once. **Once a pair has vanished, it never returns.**
3. Births and exits both proceed in order from the longer axes to the shorter ones. On the longest axis no pair is ever born.

This does not follow merely from the fact that the shape returns to a ball. If the rule for returning is changed, a pair that has vanished may come back (Figure 4, right).

**Note.** The letter d in the text is the number of dimensions, that is, the number of axes. If higher dimensions are unfamiliar, read d as 3. Unless the plane, or four and more dimensions, are mentioned, the text then reads as a story about ordinary ellipsoids.

## Abstract

From a point inside an ellipsoid, look around at the surface, measure the angle θ between the line of sight and the normal to the surface by the function −log cos θ, and average it with the volumes of the cones as weights. An earlier paper determined the stationary points of this quantity for ellipsoids in every dimension. When all semi-axes have different lengths, the stationary points are the centre and at most one pair on each axis. The longest axis has no pair; the other axes may or may not have one, depending on the shape.

In the present paper it is the shape of the ellipsoid that moves. The value at the centre is 0 only when the shape is a ball, and positive for every other shape. Keep the volume fixed and change the shape in the direction in which this value falls fastest, the distance between shapes being measured by the logarithms of the semi-axes. Then every ellipsoid returns to the ball.

We extend this path both into the past and into the future. In three or more dimensions, when all semi-axes have different lengths, on every axis except the longest a pair is born at the centre exactly once and leaves through the surface exactly once. Once a pair has vanished, it never returns. As long as the pair exists, its distance from the centre, divided by the length of the semi-axis at that moment, keeps increasing. The distance itself can decrease just before the exit for the pair on the middle axis in three dimensions; it does so if and only if the middle semi-axis is longer than the geometric mean of the other two. The order among the axes is determined as well: births and exits both proceed in order from the longer axes to the shorter ones. Start from shapes on which no pair has yet been born on any axis. As the initial shape varies, the number of possible orders of births and exits, simultaneous events aside, is the (d − 1)-th Catalan number: 2 in three dimensions, 5 in four and 14 in five; and all of them do occur.

This does not hold for every rule that leads back to the ball. For other rules, even symmetric ones under which every shape returns to the ball, a pair that has left may come back from the surface, and a pair that has been born may turn back to the centre. On the other hand, the rule of this paper is not the only one for which pairs never return; it belongs to a continuous family of such rules. In the plane the pair remains, however close the ellipse comes to a circle. No numerical computation is used in the proofs of the theorems.

## 1 Introduction

**The question.** A distorted ellipsoid returns little by little to a ball, without changing its volume. What becomes of the stationary points inside it on the way?

Assign a number to each interior point of the ellipsoid. A stationary point is a place such as a valley floor or a pass in the landscape formed by these numbers. The number used here is the average obliqueness of the lines of sight when one looks around at the surface from the point. The earlier paper *Two More Points Each Time, Still One Island* [1] determined these stationary points in every dimension. The centre is always one of them. When all semi-axes have different lengths, the others lie on the axes, one pair to an axis, on either side of the centre. The longest axis has no pair. Whether another axis has one is decided by the shape. When some axes have equal lengths, the stationary points may form circles or spheres (Section 6).

In three or more dimensions, shapes close enough to a ball have no pairs. So if an ellipsoid with pairs returns to the ball, the pairs must vanish somewhere on the way. How do they vanish? Which goes first? And can a pair that has vanished come back along the way? The paper [1] left this as an open problem.

**The way back.** There are countless ways back to the ball. In this paper we choose one that is determined by the same quantity. Look around at the surface from the centre of the ellipsoid. For a ball, every line of sight meets the surface at a right angle, so the value at the centre is 0. For any other shape it is positive. We therefore regard this value as the remoteness from the ball. Without changing the volume, we change the shape in the direction in which this value falls fastest. We call this **the way back**. Which direction is fastest depends on how the distance between shapes is measured. Here we use the ordinary distance between the logarithms of the semi-axes.

**The answer.** In three or more dimensions, suppose that all semi-axes have different lengths. Along the whole of the way back, on every axis except the longest, a pair is born at the centre exactly once, moves outwards as a fraction of the current semi-axis, and leaves through the surface exactly once (Theorem 2, Figure 2).

![](wb_en_fig1_way.pdf){width=100%}

**Figure 2.** An example of the way back in three dimensions, starting from a long, thin shape whose semi-axes are in the ratio 1 : 1.4 : 60. Left: the lengths of the three semi-axes; the volume is constant. Right: the places of the pairs, as a fraction of the way from the centre to the surface. The pair on the middle axis is born first and leaves first. The figure is an illustration from floating-point computation and is not used in the proofs.

**Not every way back will do.** It is not obvious that there is no turning back. The value at the centre keeps falling, but the quantity that decides the birth of a pair may decrease after the pair has left (end of Section 4). If the rule is changed, then even when the difference of the logarithms of any two unequal semi-axes keeps shrinking and every shape returns to the ball, a pair that has left may come back, and a pair that has been born may turn back to the centre (Theorem 5, Figure 4). That pairs never return is a consequence not of the return to the ball but of the nature of the rule. We also give a family of rules for which pairs never return (Theorem 6).

**The word "time".** Time in this paper is a scale that marks the position along the way. The words "is born", "leaves" and "returns" describe how the stationary points change as one advances along this scale. They are not meant to explain the arrow of time in physics.

**Plan.** Section 2 collects the results of [1] and defines the way back. Section 3 shows that the way back always converges to the ball. Section 4 is the core: a pair is born exactly once and leaves exactly once. Section 5 counts the orders of events among the axes. Section 6 treats semi-axes of equal length, and the plane. Section 7 gives examples in which pairs return when the rule is changed, and a family of rules under which they still do not. A limit to the extent of that family, and the reason for measuring by the logarithms of the semi-axes, are left to the appendices. The chain of proofs runs from Lemmas 1 and 2 to Proposition 1, from Proposition 1 to Theorem 2, and from Theorem 2 to Theorem 3. Theorem 5 uses Theorems 1 and 2 and formula (8); Theorem 6 uses the estimates of Proposition 1.

The theorems, propositions and lemmas are proved. The figures, and what is marked "numerically", come from floating-point computation.

## 2 The quantity for points, and the quantity for shapes

**The quantity for points.** Let d ≥ 2. Let the semi-axes be $0<l_1\le l_2\le\cdots\le l_d$ and L = diag($l_1,\dots,l_d$); write an interior point as Lq ($|q|<1$) and a surface point as Lξ ($|\xi|=1$). Write ⟨·⟩ for the uniform mean over the unit sphere, and put

$$
k=1-q\cdot\xi,\qquad \cos\theta=\frac{k}{|L(\xi-q)|\,|L^{-1}\xi|},\qquad F(q)=\langle k\,(-\log\cos\theta)\rangle.
$$

Here θ is the angle between the line of sight from the point Lq to Lξ and the outward normal there. With respect to the uniform measure on the unit sphere, k is the density of the share of the volume taken by the thin cone that spreads from the point to the surface. Stationary points are counted in the open interior |q| < 1.

We list the results of [1] that we use (Lemma 2 and Theorem 2 of [1]; Theorem 4 of [1] when some semi-axes have equal length). Let i be the number of an axis, and for 0 ≤ s ≤ 1 put

$$
A_i(s)=\frac d2\int_0^\infty(1+y)^{-\frac{d+1}2}\,\bigl(1+(1-s)y\bigr)^{\frac d2-1}\prod_{j\ne i}\Bigl(1+\frac{l_j^2}{l_i^2}\,y\Bigr)^{-\frac12}dy,
\tag{1}
$$

$$
B(s)=\frac1{d-1}\Bigl\langle\frac{1-\xi_1^2}{1-s\,\xi_1^2}\Bigr\rangle,\qquad C_i=A_i(0)-\frac1d,\qquad S_i=A_i(1)-\frac1{d-1}.
\tag{2}
$$

The sign that matters at the centre is that of $C_i$, and the one that matters at the surface is that of $S_i$.

- The point on the i-th axis at the fraction $\sqrt s$ from the centre is stationary if and only if $A_i(s)=B(s)$ (0 < s < 1). The function B is continuous and strictly increasing, with B(0) = 1/d and B(1) = 1/(d − 1). The function $A_i(s)$ is continuous and non-increasing in s.
- Hence there is a pair on the i-th axis if and only if $C_i>0>S_i$, and then there is exactly one. Moreover $S_i<C_i$.
- If $l_i<l_j$, then $C_i<C_j$ and $S_i<S_j$. For the longest axis $C_d>0$ and $S_d\ge\frac{d-2}{2(d-1)}$, and there is no pair on the longest axis.
- If any one of the ratios $l_j/l_i$ (j ≠ i) grows without bound, then $A_i(0)$ and $A_i(1)$ tend to 0.
- If all semi-axes have different lengths, the centre and these pairs are the only stationary points.

**The quantity for shapes.** We describe a shape by the logarithms of its semi-axes, $a_i=\log l_i$. To keep the volume constant is to keep the sum $a_1+\cdots+a_d$ constant. Uniform scaling does not change the stationary points, so we take the sum to be 0 and write $H=\{a:\sum_ia_i=0\}$. At the centre q = 0 we have k = 1, so the value at the centre is

$$
\Phi(a)=F(0)=\langle\log|L\xi|\rangle+\langle\log|L^{-1}\xi|\rangle.
\tag{3}
$$

By the Cauchy–Schwarz inequality $|L\xi|\,|L^{-1}\xi|\ge|\xi|^2=1$, hence Φ ≥ 0. Equality holds for almost every ξ only when all semi-axes are equal. So on H the only shape with Φ = 0 is the ball (a = 0). There is another reading of Φ, as the size of a bias in direction (Section 8).

**The way back.** On H we move the shape along the negative gradient of Φ with respect to the ordinary inner product:

$$
\dot a=-\nabla\Phi(a).
\tag{4}
$$

The dot is the derivative with respect to the time t.

The distance between the logarithms of the semi-axes is used not only because it makes the formulas simple. On the set of all ellipsoids whose axes may also turn there is essentially only one natural way to measure, and on the shapes with aligned axes it becomes the distance between the logarithms of the semi-axes (Appendix B). The proofs do not use this fact.

We write out the gradient. Let the **share** of the i-th axis be

$$
\pi_i=\Bigl\langle\frac{l_i^2\xi_i^2}{\sum_jl_j^2\xi_j^2}\Bigr\rangle,\qquad
\bar\pi_i=\Bigl\langle\frac{l_i^{-2}\xi_i^2}{\sum_jl_j^{-2}\xi_j^2}\Bigr\rangle.
$$

The former is the share in the original ellipsoid, the latter the share in the ellipsoid whose semi-axes are the reciprocals. Each family of shares sums to 1. Differentiate (3): the derivative of $\langle\log|L\xi|\rangle$ with respect to $a_i$ is $\pi_i$, and that of $\langle\log|L^{-1}\xi|\rangle$ is $-\bar\pi_i$. Hence

$$
\dot a_i=-g_i,\qquad g_i=\pi_i-\bar\pi_i,\qquad \sum_ig_i=0.
\tag{5}
$$

The shares can be written with the quantities of [1]. Let ξ be the direction of a standard normal vector Z, write the denominator as $\frac1b=\frac12\int_0^\infty e^{-bu/2}du$, and take the mean:

$$
\pi_i=\frac12\int_0^\infty\frac{l_i^2}{1+ul_i^2}\prod_{j=1}^d(1+ul_j^2)^{-\frac12}\,du=\frac{A_i(0)}d.
\tag{6}
$$

The second equality is the substitution $y=ul_i^2$. The share $\bar\pi_i$ is obtained from (6) by replacing every $l_j$ by $l_j^{-1}$.

The longer the axis, the larger $\pi_i$ and the smaller $\bar\pi_i$. So $g_i$ is larger for longer axes: on the way back, longer axes shrink relative to shorter ones.

## 3 The way back always converges to the ball

**Theorem 1.** Let d ≥ 2.

1. From every point of H, the solution of (4) exists for all time, past and future. The volume is constant. The order of the lengths of the semi-axes is preserved, and equal lengths stay equal. Unless the shape is a ball, Φ strictly decreases, and so does the difference $|a_i-a_j|$ for any two axes of different lengths.
2. As t → ∞ the shape tends to the ball. Put γ = 4/(d + 2). For every solution starting from a shape other than the ball there is a nonzero vector v with

$$
a(t)=v\,e^{-\gamma t}+O(e^{-3\gamma t}),\qquad \Phi(a(t))\sim\frac\gamma2|v|^2e^{-2\gamma t}.
$$

3. Put $D_i=a_d-a_i$. If δ > 0 and $D_i\ge\delta$, then

$$
-\dot D_i\ge c_\delta,\qquad c_\delta=\frac{1-e^{-2\delta}}{d+2}>0.
\tag{7}
$$

Hence, if $l_i<l_d$, then $D_i$ grows without bound as one goes back into the past.

*Proof.* Part 1. The right-hand side of (5) is smooth in a, and $|g_i|\le1$, so the solution exists for all time. The volume is constant because $\sum g_i=0$. If $l_i=l_j$, then $g_i=g_j$; so by uniqueness of solutions equal axes stay equal, and the order of different axes is never exchanged. If $l_i<l_j$, then $g_i<g_j$, so $a_j-a_i$ strictly decreases. Finally $\dot\Phi=-\sum g_i^2$, which is always negative unless the shape is a ball.

Part 2. The width $a_d-a_1$ decreases. Since the sum is 0, a is bounded. Suppose the limit of the width were positive. The shapes with ordered semi-axes whose width lies between this limit and the initial width form a compact set, on which $g_d-g_1$ has a positive lower bound. So the width would decrease without bound, a contradiction. Hence a → 0.

The rate is determined by the second derivative of Φ at the ball. With $p_i=l_i^2\xi_i^2/\sum_jl_j^2\xi_j^2$, the Hessian matrix of $\langle\log|L\xi|\rangle$ is $2\langle\mathrm{diag}(p)-pp^{\mathsf T}\rangle$. At the ball $p_i=\xi_i^2$, and $\langle\xi_i^2\rangle=\frac1d$, $\langle\xi_i^2\xi_j^2\rangle=\frac1{d(d+2)}$ for i ≠ j, $\langle\xi_i^4\rangle=\frac3{d(d+2)}$, so on H it is multiplication by 2/(d + 2). The second term of (3) contributes the same, and together they give γ. Since Φ(−a) = Φ(a), there are no cubic terms, and $g(a)=\gamma a+O(|a|^3)$. It follows first that a tends to 0 faster than $e^{-\gamma t/2}$. Next, from $\frac d{dt}\log|a|=-\gamma+O(|a|^2)$, the quantity $e^{\gamma t}|a|$ converges to a positive value. Finally, integrating $\frac d{dt}(e^{\gamma t}a)=O(e^{-2\gamma t})$ gives the formula.

Part 3. We have $-\dot D_i=g_d-g_i\ge\pi_d-\pi_i$. The shares depend only on ratios, so we may take $l_d=1$. Taking the difference in (6),

$$
\begin{aligned}\pi_d-\pi_i&=\frac12\int_0^\infty\frac{1-l_i^2}{(1+u)(1+ul_i^2)}\prod_j(1+ul_j^2)^{-\frac12}du\\&\ge\frac{1-l_i^2}2\int_0^\infty(1+u)^{-2-\frac d2}du=\frac{1-l_i^2}{d+2}.\end{aligned}
$$

Insert $l_i\le e^{-\delta}$. As one goes back into the past $D_i$ increases, so its rate of increase always stays above a fixed positive number. ∎

## 4 Once a pair has vanished, it never returns

The pair on the i-th axis is born when $C_i$ passes from negative to positive, and leaves through the surface when $S_i$ passes from negative to positive. So, to show that a pair never returns, it is enough to show that $C_i$ and $S_i$ are always increasing when they pass through 0.

**Theorem 2.** Let d ≥ 3, and let all semi-axes have different lengths. Extend the way back both into the past and into the future. For every axis i except the longest the following hold.

1. Each of $C_i$ and $S_i$ is 0 exactly once, and there it passes from negative to positive. $C_i$ comes first.
2. There is a pair on the i-th axis exactly at the times strictly between these two. The pair is born at the centre exactly once and leaves through the surface exactly once.
3. While the pair exists, its fraction $\sqrt{s_i}$ from the centre strictly increases, running from 0 to 1.

So once a pair has vanished, it never returns. The core is the following proposition.

**Proposition 1.** Let d ≥ 3 (some semi-axes may have equal length). If $S_i\le0$, then for every s in [0, 1] the derivative along the way back, with s held fixed, satisfies

$$
\partial_tA_i(s)>0.
$$

If $C_i=0$, then $S_i<C_i=0$. So Proposition 1 can be used both where $C_i$ becomes 0 and where $S_i$ becomes 0. The point is that a single inequality settles both events.

### The easy case first

If the i-th axis is not shrinking at the moment ($\dot a_i\ge0$), the reason is short. $A_i(s)$ depends only on the ratios $l_j/l_i$ and decreases in each $l_j$ (j ≠ i). Put $\widetilde W_j=-\partial A_i(s)/\partial a_j>0$ (the derivative is taken coordinate by coordinate, before imposing the condition that the sum is 0). Then

$$
\partial_tA_i(s)=\sum_{j\ne i}\widetilde W_j\,(\dot a_i-\dot a_j).
$$

The longer the axis, the larger $\widetilde W_j$ (see (9) below) and the smaller $\dot a_j=-g_j$. These are two sequences ordered in opposite directions, so by Chebyshev's sum inequality $\sum_{j\ne i}\widetilde W_j\dot a_j$ is at most the sum of the $\widetilde W_j$ times the mean of the $\dot a_j$ (j ≠ i). Since the volume is constant, this mean is $-\dot a_i/(d-1)$. Hence

$$
\partial_tA_i(s)\ge\frac d{d-1}\,\dot a_i\sum_{j\ne i}\widetilde W_j,
$$

and the right-hand side is positive if $\dot a_i>0$. If $\dot a_i=0$ and the shape is not a ball, the inequality is strict, so $\partial_tA_i(s)>0$ in this case too. For if the remaining axes all had the same length, their velocities would all be equal, and as the sum is 0, all velocities would be 0. But axes of different lengths have different velocities, so this contradicts the shape not being a ball. So the remaining axes are not all of the same length, and the sum inequality is strict. The shortest axis always grows unless the shape is a ball. This already shows that the pair on the shortest axis never returns.

What remains is an axis that crosses a threshold while it shrinks. This really happens when there are other, much shorter axes. The short axes grow fast, and so work against the shrinking of the ratios seen from the i-th axis. We show with explicit numbers that this loss is smaller than the gain that comes from the long axes. Two preparations are needed.

### First preparation: while $S_i\le0$, $A_i(0)$ is small

**Lemma 1.** If d ≥ 3 and $S_i\le0$, then $A_i(0)<\frac7{10}$ for d = 3, and $A_i(0)<\frac{13}{24}$ for d ≥ 4.

*Proof.* Put $r_j=l_j/l_i$, $\kappa=\frac d2-1$ and

$$
f(y)=\tfrac12(1+y)^{-\frac32}Q(y)^{-\frac12},\qquad Q(y)=\prod_{j\ne i}(1+r_j^2y).
$$

By (1), $A_i(0)/d=\int f\,dy=\pi_i$ and $A_i(1)/d=\int f\,(1+y)^{-\kappa}dy$.

For comparison consider $f_\sigma(y)=\frac12(1+y)^{-3/2}(1+\sigma^2y)^{-1/2}$, in which only one other axis is left. Since $\int f_\sigma\,dy=1/(1+\sigma)$, we can take σ > 0 so that this equals $\pi_i$. As d ≥ 3, Q contains at least two positive $r_j$, so $(Q(y)-1)/y$ is strictly increasing and grows without bound. The inequality $f<f_\sigma$ is the same as $(Q(y)-1)/y>\sigma^2$. Since f and $f_\sigma$ have the same integral, the difference $f-f_\sigma$ changes sign exactly once, from positive to negative. Let η be the value of $(1+y)^{-\kappa}$ at the point of change. Then $(f-f_\sigma)\bigl((1+y)^{-\kappa}-\eta\bigr)\ge0$, and integration gives

$$
\frac{A_i(1)}d\ge\int_0^\infty f_\sigma(y)(1+y)^{-\kappa}\,dy.
$$

We compute the right-hand side by the substitution $\sqrt{(1+\sigma^2y)/(1+y)}=1+(\sigma-1)v$ (to be read as a limit when σ = 1). With $\pi=1/(1+\sigma)$ we have $f_\sigma\,dy=\pi\,dv$ and $\frac1{1+y}=(1-v)(1+(1-2\pi)v)$, so the right-hand side is

$$
\pi\,J(\pi),\qquad J(\pi)=\int_0^1(1-v)^\kappa\bigl(1+(1-2\pi)v\bigr)^\kappa dv.
$$

Since $f_\sigma$ decreases with σ, $\pi J(\pi)$ is strictly increasing in π.

Let c be 7/10 for d = 3 and 13/24 for d ≥ 4, and put $\pi_0=c/d$. It is enough to show $c\,J(\pi_0)>\frac1{d-1}$. For if $\pi_i\ge\pi_0$, then $A_i(1)\ge d\,\pi_0J(\pi_0)=c\,J(\pi_0)>\frac1{d-1}$, contrary to $S_i\le0$.

- d = 3: $1-2\pi_0=\frac8{15}$ and κ = 1/2. The square root is concave, so comparing the two ends gives $\sqrt{1+\frac8{15}v}\ge1+\frac v5$. Hence $J(\pi_0)\ge\frac23+\frac4{75}=\frac{18}{25}$, and $\frac7{10}\cdot\frac{18}{25}=0.504>\frac12$.
- d = 4: κ = 1, $J(\pi_0)=\frac{2-\pi_0}3$ and $\pi_0=\frac{13}{96}$. Since $\frac{13}{24}\bigl(2-\frac{13}{96}\bigr)=\frac{2327}{2304}>1$, we get $c\,J(\pi_0)>\frac13$.
- d ≥ 5: $1-2\pi_0\ge\frac35$ and $\kappa\ge\frac32$. By Bernoulli's inequality $J(\pi_0)\ge\frac2d\bigl(1+\frac35\cdot\frac\kappa{\kappa+2}\bigr)\ge\frac{88}{35d}$. Since $\frac{13}{24}\cdot\frac{88}{35}>\frac54\ge\frac d{d-1}$, we get $c\,J(\pi_0)>\frac1{d-1}$. ∎

### Second preparation: longer axes count for more

Write N(y) for the integrand of (1) without the factor d/2 (with s held fixed), and put

$$
k_j(y)=\frac{r_j^2y}{1+r_j^2y},\qquad W_j=\int_0^\infty N(y)\,k_j(y)\,dy,\qquad w_j=\frac{W_j}{W_i}.
$$

Then $r_i=1$ and $w_i=1$. Since $0\le k_j\le1$, $N(y)\le(1+y)^{-3/2}$ and $|g_j|\le1$, we may differentiate in time under the integral. From $\frac d{dt}\log r_j=g_i-g_j$ we get

$$
\frac{\partial_tA_i(s)}{(d/2)\,W_i}=\sum_jw_j\,(g_j-g_i).
\tag{8}
$$

The number $w_j$ is a weight that says how much the motion of the j-th axis counts for the i-th axis. The $\widetilde W_j$ of the preceding subsection is $(d/2)W_j$.

**Lemma 2.** If $r_j>1$, then $w_j\ge\frac{3r_j}{2+r_j}>1$; if $r_j<1$, then $w_j\le\frac{3r_j}{2+r_j}<1$. Moreover, $w_j$ is larger for longer axes:

$$
l_j<l_m\ \Longrightarrow\ w_j<w_m .
\tag{9}
$$

*Proof.* (9) holds because $k_j$ increases with $r_j$. Put $r=r_j$ and compare with $N_0(y)=(1+y)^{-3/2}(1+r^2y)^{-1/2}$, the case of only two axes. The ratio

$$
\frac{N(y)}{N_0(y)}=\Bigl(1-\frac{s\,y}{1+y}\Bigr)^{\frac d2-1}\prod_{m\ne i,j}(1+r_m^2y)^{-\frac12}
$$

is non-increasing in y. On the other hand $k_j/k_i=r^2(1+y)/(1+r^2y)$ decreases in y if r > 1 and increases if r < 1. Now $w_j$ is the mean of $k_j/k_i$ with weight $N\,k_i$. To replace the weight $N_0\,k_i$ by $N\,k_i$ is to multiply it by a non-increasing function, so the mean of a decreasing function does not go down, and the mean of an increasing function does not go up. Hence $w_j$ is at least the value for two axes if r > 1, and at most that value if r < 1.

The case of two axes can be computed. Since $\int N_0\,dy=\frac2{1+r}$, we have $\int N_0k_j\,dy=-r\,\frac{\partial}{\partial r}\int N_0\,dy=\frac{2r}{(1+r)^2}$. Integrating $(y\,N_0)'$ gives $3\int N_0k_i\,dy+\int N_0k_j\,dy=2\int N_0\,dy$, so $\int N_0k_i\,dy=\frac{2(2+r)}{3(1+r)^2}$. The ratio is $\frac{3r}{2+r}$. ∎

### Proof of Proposition 1

Let $S_i\le0$. We split the right-hand side of (8) in two, according to $g_j=\pi_j-\bar\pi_j$:

$$
\sum_jw_j(g_j-g_i)=\sum_jw_j(\pi_j-\pi_i)-\sum_jw_j(\bar\pi_j-\bar\pi_i)\ge\sum_jw_j(\pi_j-\pi_i)-\Lambda .
$$

The first sum on the right is called the **gain** and Λ the **loss**; Λ is defined in (11).

**The gain.** By Lemma 2, $w_j-1$ and $\pi_j-\pi_i$ have the same sign (both are 0 if $r_j=1$), so $w_j(\pi_j-\pi_i)\ge\pi_j-\pi_i$. Summing over j and using $\sum\pi_j=1$,

$$
\sum_jw_j(\pi_j-\pi_i)\ge1-d\,\pi_i=1-A_i(0).
\tag{10}
$$

**The loss.** On the side of the reciprocals, $-w_j(\bar\pi_j-\bar\pi_i)$ is negative only for short axes ($r_j<1$). Comparing the integrands in (6) for $\bar\pi$ gives $\bar\pi_i\ge r_j^2\,\bar\pi_j$, so the total loss Λ satisfies

$$
\Lambda=\sum_{r_j<1}w_j(\bar\pi_j-\bar\pi_i)\le\sum_{r_j<1}\frac{3r_j(1-r_j^2)}{2+r_j}\,\bar\pi_j.
\tag{11}
$$

It is enough to show that the gain exceeds the loss.

*d ≥ 4.* For 0 ≤ r ≤ 1 we have $\frac{3r(1-r^2)}{2+r}<\frac{11}{24}$. This is the same as $72r^3-61r+22>0$, and the minimum of the left-hand side is $22-\frac{122}3\sqrt{\frac{61}{216}}>0$ (compare the squares: $\frac{122^2\cdot61}{9\cdot216}<468<22^2$). Since $\sum\bar\pi_j=1$, we get $\Lambda\le\frac{11}{24}$. By Lemma 1 and (10) the gain is greater than $1-\frac{13}{24}=\frac{11}{24}$.

*d = 3.* Since $S_i\le0$, the i-th axis is not the longest. If there is no shorter axis, then Λ = 0 and the gain is positive. If there is one, there are exactly one shorter axis j and one longer axis m. From $\bar\pi_j+\bar\pi_i\le1$ and $\bar\pi_i\ge r_j^2\bar\pi_j$ we get $\bar\pi_j\le\frac1{1+r_j^2}$, so

$$
\Lambda\le\frac{3r_j(1-r_j^2)}{(2+r_j)(1+r_j^2)}<\frac38.
$$

The last inequality is the same as $9r^3+2r^2-7r+2>0$. By $r(3r-\frac43)^2\ge0$ the left-hand side is at least $10r^2-\frac{79}9r+2$, which is positive because its discriminant is negative.

For the gain we need a better estimate than (10). Comparing the integrands in (6) gives $\pi_m\le r_m^2\pi_i$. With $\pi_j\le\pi_i$ and Lemma 1 ($\pi_i<\frac7{30}$),

$$
r_m^2\ge\frac{\pi_m}{\pi_i}\ge\frac{1-2\pi_i}{\pi_i}>\frac{16}7>\frac94,
$$

so $r_m>\frac32$ and, by Lemma 2, $w_m>\frac97$. Since $\pi_j-\pi_i\le0$ and $w_j\le1<\frac97$, we have $w_j(\pi_j-\pi_i)\ge\frac97(\pi_j-\pi_i)$. Hence

$$
\sum_\nu w_\nu(\pi_\nu-\pi_i)\ge\frac97(1-3\pi_i)>\frac97\cdot\frac3{10}=\frac{27}{70}>\frac38>\Lambda.\qquad\rule{0.55em}{0.55em}
$$

### Proof of Theorem 2

Part 1. If $C_i=0$, then $S_i<0$, and Proposition 1 with s = 0 gives $\dot C_i>0$. If $S_i=0$, then s = 1 gives $\dot S_i>0$. A function that is increasing wherever it is 0 can be 0 at most once: between two zeros there would have to be a place where it passes through 0 downwards.

As one goes back into the past, $l_d/l_i$ grows without bound by part 3 of Theorem 1, so $A_i(0)$ and $A_i(1)$ tend to 0. Hence both $C_i$ and $S_i$ are negative sufficiently far in the past. In the future the shape tends to the ball, so $C_i\to1-\frac1d>0$ and $S_i\to\frac{d-2}{2(d-1)}>0$. So each of them is 0 exactly once. Since $S_i<C_i$, $C_i$ comes first.

Part 2 holds because there is a pair exactly when $C_i>0>S_i$.

Part 3. While the pair exists, $s_i$ is the root of $A_i(s)-B(s)=0$. For 0 < s < 1 we have $\partial_sA_i\le0<B'$, so by the implicit function theorem

$$
\dot s_i=\frac{\partial_tA_i(s_i)}{B'(s_i)-\partial_sA_i(s_i)}>0.
$$

The numerator is positive by Proposition 1, because $S_i<0$. That the limits at the two end times are 0 and 1 follows from the continuity of $A_i-B$ and the uniqueness of the root. ∎

### What is not claimed

The condition $S_i\le0$ cannot be removed from Proposition 1. After the pair has left, $C_i$ may decrease. Let d ≥ 3, fix a direction ω ∈ H whose components are in the order of the lengths and which has $\omega_{d-1}>0$, and let a = εω (ε > 0). By the expansion $A_i(0)=1+\frac{2d}{d+2}a_i+O(|a|^2)$ at the ball and the proof of Theorem 1,

$$
\dot C_{d-1}=-\frac{2d\gamma}{d+2}\,\varepsilon\,\omega_{d-1}+O(\varepsilon^2),
$$

which is negative if ε is small enough. Even so, $S_{d-1}>0$ by then, so the pair does not return.

What keeps increasing in Theorem 2 is the **fraction** $\sqrt{s_i}$ from the centre. The distance from the centre in the original length, $l_i\sqrt{s_i}$, need not.

**Proposition 2.** Let d = 3 and $l_1<l_2<l_3$. Let T be the time at which the pair on the middle axis leaves, and let $X=l_2\sqrt{s_2}$ be its distance from the centre while it exists. The sign of $l_2^2-l_1l_3$ does not change along the way back. So it is enough to measure the semi-axes once, at any time on the way, to know which of the following holds.

| semi-axes | middle axis | distance X from the centre |
|:------------------|:----------------|:------------------------------------------|
| $l_2^2>l_1l_3$ | shrinks | strictly decreases just before the exit |
| $l_2^2=l_1l_3$ | does not change | strictly increases as long as the pair exists |
| $l_2^2<l_1l_3$ | grows | strictly increases as long as the pair exists |

In every case the fraction $\sqrt{s_2}$ keeps increasing (Theorem 2).

*Proof.* Since $a_1+a_2+a_3=0$, putting $h=\frac{a_3-a_1}2$ and $b=a_2$ we have

$$
a=\Bigl(-h-\frac b2,\ b,\ h-\frac b2\Bigr),\qquad b=\frac13\log\frac{l_2^2}{l_1l_3}.
$$

Hold h fixed and put $P(b)=\Phi(-h-\frac b2,\,b,\,h-\frac b2)$. The shape with the sign of b reversed is obtained by reversing all signs of a and exchanging the first and third components. Neither changes Φ, so P is an even function. By the Hessian matrix in the proof of Theorem 1, the second derivative of Φ in a direction x is twice the mean of the variance of the components of x with the weights p, plus a term of the same form from the side of the reciprocals. The variance is 0 only when all components of x are equal, so on H the second derivative is positive in every direction, and $P''>0$. Hence $P'(b)$ has the same sign as b. By (5),

$$
P'(b)=g_2-\frac{g_1+g_3}2=\frac32\,g_2,
$$

so $\dot b=\dot a_2=-g_2$ has the sign opposite to b, and is 0 if b = 0. We held h fixed only while differentiating; this relation of signs holds for every shape. A shape with b = 0 moves with b = 0. Since solutions are unique, no other path can reach b = 0 in finite time. So the sign of b does not change.

If b ≤ 0, then $\dot a_2\ge0$, and $\dot s_2>0$ while the pair exists, so X strictly increases.

Let b > 0. We look at $\dot s_2$ just before the exit. In three dimensions $\xi_1$ is uniformly distributed on [−1, 1], so as s → 1

$$
B'(s)=\frac12\int_0^1\frac{x^2(1-x^2)}{(1-sx^2)^2}\,dx\ \longrightarrow\ \frac12\int_0^1\frac{x^2}{1-x^2}\,dx=\infty
$$

(the integrand increases with s, so monotone convergence applies). On the other hand, by (8) and $0\le k_j\le1$, $N(y)\le(1+y)^{-3/2}$, $|g_j-g_2|\le2$, the absolute value of $\partial_tA_2(s)$ is at most $\frac32\cdot2\cdot(2\cdot2)=12$ for every shape, and $\partial_sA_2\le0$. So $0<\dot s_2\le\partial_tA_2(s_2)/B'(s_2)\to0$. Hence, as t tends to T from below,

$$
\dot X=l_2\Bigl(\dot a_2\sqrt{s_2}+\frac{\dot s_2}{2\sqrt{s_2}}\Bigr)\ \longrightarrow\ l_2(T)\,\dot a_2(T)<0.\qquad\rule{0.55em}{0.55em}
$$

In terms of lengths: the distance decreases at the end when the middle axis is longer than the geometric mean of the shortest and the longest. The reason is that the ellipsoid itself is shrinking in that direction. The remaining fraction of the way to the surface goes on decreasing all the while. The example of Figure 2 has $1.4^2<1\cdot60$ and belongs to the case in which the distance, too, keeps increasing. When $l_2^2$ is only slightly larger than $l_1l_3$, the middle axis shrinks slowly. Numerically, the distance then begins to decrease only very close to the surface.

That $B'$ grows without bound, which was used in the proof, is special to three dimensions; in four and more dimensions $B'(1)$ is finite. Whether the same thing happens in four or more dimensions is not discussed here.

## 5 How many ways back are there?

In this section, too, let d ≥ 3 and let all semi-axes have different lengths. Put n = d − 1 and leave out the longest axis and renumber the remaining n axes **in decreasing order of length** as j = 1, …, n. This j-th axis is the (d − j)-th in the original numbering. Let $b_j$ be the time at which its pair is born and $e_j$ the time at which it leaves.

For any given shape, both C and S are larger for longer axes. Each of them passes from negative to positive only once, so the longer axes change first:

$$
b_1<b_2<\cdots<b_n,\qquad e_1<e_2<\cdots<e_n,\qquad b_j<e_j .
\tag{12}
$$

The pair that is born first leaves first. The only freedom left is how the births and the exits are interleaved.

**Theorem 3.** Start from shapes with no pairs on which no pair has yet been born (C < 0 on every axis except the longest). The number of possible orders is given below, and every one of them does occur.

1. When no two times coincide, there are at most $\mathrm{Cat}(n)=\frac1{n+1}\binom{2n}n$ orders of the 2n events.
2. When orders with simultaneous events are counted as separate orders, there are at most $\sum_{m=1}^n\frac1n\binom nm\binom n{m-1}2^{m-1}$ (the little Schröder numbers).
3. Every one of them does occur.

| Dimension d | 3 | 4 | 5 | 6 |
|:----------------------------------|:---:|:---:|:---:|:---:|
| orders without coinciding times | 2 | 5 | 14 | 42 |
| coinciding times counted as well | 3 | 11 | 45 | 197 |

![](wb_en_fig2_orders.pdf){width=100%}

**Figure 3.** The five orders in four dimensions. A horizontal bar shows the period during which the axis has a pair. The horizontal direction gives the order of the six events, not the length of time. The numbers at the top show how the number of stationary points changes. All five are examples obtained by integrating (4) numerically; they are illustrations. The initial ratios of the semi-axes are, from the left, 1 : 1.152 : 2.009 : 61.947, 1 : 1.745 : 2.726 : 65.49, 1 : 12.467 : 13.907 : 584.861, 1 : 1.09 : 6.896 : 230.377 and 1 : 4.19 : 11.969 : 266.319. Since the pair born first leaves first, the matching of births and exits differs from the matching of opening and closing brackets used in the proof below.

*Proof of 1 and 2.* Write a birth as an opening bracket and an exit as a closing bracket. By (12), at no stage do the closing brackets outnumber the opening ones. The numbers of the axes are fixed by (12), so the order is determined by a correct arrangement of n pairs of brackets. The number of these is the Catalan number.

By (12), the only events that can coincide are $e_h=b_j$ (h < j). Resolve this as "close, then open"; it becomes a mark placed on a closing bracket immediately followed by an opening one in a correct arrangement. This correspondence is one to one. There are $\frac1n\binom nm\binom n{m-1}$ arrangements with m peaks (the Narayana numbers), and each has m − 1 such places, so there are $2^{m-1}$ ways to place the marks.

*Proof of 3.* Fix an order; we look for an initial shape for which it occurs. We determine upper bounds for the differences between neighbouring axes one after another, and then the differences themselves all at once by a fixed point theorem.

*Estimates of the times.* Let K be a number with $e^K>d^2-1$. Keeping only the factor of the longest axis in the product in (1) gives $\pi_i\le1/(1+e^{D_i})$. So if $D_i\ge K$, then $\pi_i<\frac1{d^2}$, that is, $C_i<0$. Moreover, if δ > 0 is small enough, then $D_i\le\delta$ implies $S_i>0$. Indeed $l_j/l_i\le e^\delta$ for every j, so $A_i(1)$ has a lower bound that tends to $\frac d{2(d-1)}>\frac1{d-1}$ as δ → 0.

Let $x_j=a_{d-j+1}-a_{d-j}\ge0$ be the differences of the logarithms of neighbouring axes of the initial shape (in the original numbering from the shortest). The difference of the logarithms between the longest axis and the j-th axis is $a_d-a_{d-j}=x_1+\cdots+x_j$. Put $x_1=K$. Differences equal to 0 are allowed. Proposition 1 holds also when some axes are equal, so the proof of part 1 of Theorem 2 applies as it stands to every axis shorter than the longest, and $b_j$ and $e_j$ are uniquely determined. Axes of equal length have equal times. Initially all n axes other than the longest have C < 0. The time with $C_i=0$ comes only after $D_i<K$, and $S_i=0$ occurs only while $D_i>\delta$. From $|\dot D_i|\le2$ and (7) we get

$$
\frac{x_1+\cdots+x_j-K}2\le b_j<e_j\le\frac{x_1+\cdots+x_j}{c_\delta}.
\tag{13}
$$

The upper bound on the right does not depend on the differences of the later axes. This is the key. By Proposition 1 the derivative is positive wherever $C_i$ or $S_i$ is 0, so $b_j$ and $e_j$ are continuous in x.

*The box.* Put $M_1=K$ and choose, for j = 2, …, n in turn, $M_j$ with $\frac{M_j}2>1+\frac{M_1+\cdots+M_{j-1}}{c_\delta}$. Consider the box $0\le x_j\le M_j$ (j ≥ 2). On the face $x_j=0$ we have $b_j=b_{j-1}$, and on the face $x_j=M_j$ we have $b_j>e_{j-1}+1$.

*The target times.* In the desired order, let h be the number of pairs that have left by the time $b_j$ (simultaneous ones included; 0 ≤ h ≤ j − 1). Put $e_0=0$, and define the target $T_j$ (j = 2, …, n) as follows.

- If $b_j=e_h$ is prescribed, $T_j=\max(b_{j-1},e_h)$.
- If nothing is prescribed and h < j − 1, $T_j=\frac12\bigl(\max(b_{j-1},e_h)+\max(b_{j-1},e_{h+1})\bigr)$.
- If nothing is prescribed and h = j − 1, $T_j=e_{j-1}+1$.

On the whole box $e_1\le\cdots\le e_{j-1}$ and $b_{j-1}<e_{j-1}$, so $b_{j-1}\le T_j\le e_{j-1}+1$. The function $f_j=b_j-T_j$ is continuous in x, at most 0 on the face $x_j=0$, and positive on the face $x_j=M_j$.

*Hitting all targets at once.* Let Π be the componentwise truncation to the box, and consider the map $x\mapsto\Pi(x-f(x))$. By Brouwer's fixed point theorem it has a fixed point. If $0<x_j<M_j$, then $f_j=0$. If $x_j=0$, then $f_j\ge0$ because it is a fixed point, and $f_j\le0$ by the sign on the face, so again $f_j=0$. The case $x_j=M_j$ is incompatible with $f_j>0$. Hence $b_j=T_j$ for all j.

*The order is the desired one.* We use induction on j. For j = 1 there is only $b_1<e_1$, which always holds. Suppose that the first j − 1 axes have different lengths and that their events are in the desired order. If a coincidence is prescribed, then $b_{j-1}<e_h$ in the desired order, so $b_j=e_h>b_{j-1}$. If nothing is prescribed and h < j − 1, then $b_{j-1}<e_{h+1}$, so $b_j$ lies strictly between $\max(b_{j-1},e_h)$ and $e_{h+1}$. If nothing is prescribed and h = j − 1, then $b_j=e_{j-1}+1$. In every case $b_j>b_{j-1}$, so $x_j>0$; the j-th axis also has a different length, and $e_{j-1}<e_j$. This completes the induction. A $b_j$ without prescription always lies strictly between the neighbouring events, so no coincidence occurs that was not prescribed. ∎

An order without coinciding times does not change when the shape is changed slightly. So none of them occurs merely by accident, on a single shape.

**Starting in the middle.** Suppose that at the start u pairs have already left, r pairs exist, and w pairs are not yet born (u + r + w = n). Then there are $\binom{2w+r}w-\binom{2w+r}{w-1}$ orders without coinciding times (with $\binom{2w+r}{-1}=0$). This is the number of paths that start at height r, go up w times and down r + w times, and reach 0 without becoming negative. If one puts "born, then leaves" u times at the beginning, followed by "born" r times, one gets an order of Theorem 3, so all of them do occur. This is the number obtained as the initial shape varies; once the shape is fixed, the order is fixed. If one starts from a shape on a threshold, one counts by the state immediately after the start, and does not include the event at the starting time in the order. That is, an axis with $C_i=0$ counts towards r, and an axis with $S_i=0$ towards u. By Proposition 1 both $C_i$ and $S_i$ are increasing wherever they are 0, so the state immediately after the start is always uniquely determined.

## 6 Semi-axes of equal length, and the plane

**Semi-axes of equal length.** Suppose there are M different lengths, with M ≥ 2 and d ≥ 3. Axes of equal length share the same $C_i$, $S_i$ and $A_i$. By [1], the stationary points are the centre and one sphere for each length with $C>0>S$. The sphere lies in the space spanned by the axes of that length, and its radius, measured as a fraction, is $\sqrt{s_i}$. It is a pair if there is one axis of that length, and a circle if there are two. Along the way back equal lengths stay equal (Theorem 1).

Proposition 1 holds also when some axes have equal length. So Theorem 2 holds as it stands for each group except the longest, with "pair" replaced by "sphere". Theorem 3 also holds, with n = M − 1 and with the differences taken between groups. For example, in a prolate (long, thin) spheroid in three dimensions, a circle perpendicular to the longest axis is born exactly once and leaves exactly once.

**The plane.** For d = 2 things are different. In this case the solution can be written down completely.

**Theorem 4.** Let d = 2 and $R=l_2/l_1=e^D>1$. The way back is

$$
\sinh\frac{D(t)}2=e^{-t}\,\sinh\frac{D(0)}2.
$$

Extend it into the past as well. Then the pair on the short axis is born at the centre exactly once, when R = 3. For 1 < R < 3 it lies at $s_1=1-\frac{(R-1)^2}4$, and its fraction from the centre keeps increasing and tends to 1. But it does not leave through the surface in finite time.

*Proof.* For d = 2, (1) gives $A_1(s)=\frac2{1+R}$, independent of s. By (6), $\pi_1=\frac1{1+R}$ and $\pi_2=\frac R{1+R}$, and on the side of the reciprocals the two are exchanged. So $\dot D=-(g_2-g_1)=-2\,\frac{R-1}{R+1}=-2\tanh\frac D2$, and the derivative of $\sinh\frac D2$ is $-\sinh\frac D2$. The quantity $C_1=\frac2{1+R}-\frac12$ is 0 at R = 3 and increases as R decreases. The quantity $S_1=\frac2{1+R}-1$ is negative for every R > 1. Computing the mean over the circle gives $B(s)=\frac1{1+\sqrt{1-s}}$, so $A_1(s)=B(s)$ yields $\sqrt{1-s}=\frac{R-1}2$. ∎

In three or more dimensions the pairs leave because $S=\frac{d-2}{2(d-1)}$ is positive at the ball. In the plane this is exactly 0.

## 7 When the rule is changed

**What remains.** If only the pace of time is changed, the path is the same, and so are the orders of events. For example, nothing changes if Φ is replaced by φ(Φ) with a strictly increasing smooth function φ (φ′ > 0). Also, in three or more dimensions, on every path to the ball that starts from the island of shapes with the largest number of stationary points (a connected region on the map of shapes [1]) and passes only through shapes whose semi-axes all have different lengths, the pairs vanish for the last time in order from the longer axes [1].

But "never returns" does not remain.

In this section and in Appendix A we use words as follows. Consider an interval of time during which an axis has a pair. At the left end of the interval, we say that the pair is born at the centre if its place tends to the centre, and that it returns from the surface if its place tends to the surface. At the right end, we say that the pair turns back to the centre and vanishes in the former case, and that it leaves through the surface in the latter.

**Theorem 5.** Let d ≥ 3. There are rules of the following kinds.

1. There is a function on H that is smooth, symmetric under permutations of the axes and strictly convex, with its minimum only at the ball, such that every path along its negative gradient returns to the ball and the difference $|a_i-a_j|$ of the logarithms of any two unequal semi-axes keeps shrinking. Nevertheless both of the following occur.
   - (a) From a certain initial shape, the pair on an axis that is neither the shortest nor the longest leaves through the surface and later returns from the surface.
   - (b) From another initial shape, the pair on an axis that is neither the shortest nor the longest is born at the centre and later turns back to the centre and vanishes.
2. If the function Φ is kept and only the inner product on H (the metric) is replaced by a smooth, symmetric one, there is a single metric for which both (a) and (b) occur.

*Proof of 1.* For λ > 0 put

$$
\Psi_\lambda(a)=\frac1\lambda\log\Bigl(\frac1d\sum_je^{-\lambda a_j}\Bigr).
$$

On H it is smooth, symmetric and strictly convex, with its minimum only at the ball. The components of its gradient are $\psi_i=\frac1d-e^{-\lambda a_i}/\sum_je^{-\lambda a_j}$, larger for longer axes. If the shortest axis is unique, then as λ → ∞ the direction $-\psi$ in which the shape moves tends to $(1-\frac1d,-\frac1d,\dots,-\frac1d)$. Only the shortest axis grows, and the differences between the logarithms of the other axes hardly change.

Fix an axis i with 1 < i < d. Take two shapes whose semi-axes all have different lengths, one with $S_i=0$ and one with $C_i=0$; such shapes exist by Theorem 2. In (8) replace g by ψ, and take s = 1 for the first shape and s = 0 for the second. As λ → ∞, $\psi_1-\psi_i\to-1$ and $\psi_j-\psi_i\to0$ for the other j, so for both shapes the right-hand side tends to $-w_1<0$ (the value of $w_1$ depends on the shape and on s). So we can choose one large λ for which $\dot S_i<0$ at the first shape and $\dot C_i<0$ at the second.

Take ε > 0 small enough and put $\Psi=\Psi_\lambda+\varepsilon\Phi$. The two inequalities still hold at the two shapes. The function Φ is strictly convex on H: for the Hessian matrix in the proof of Theorem 1, $x^{\mathsf T}(\mathrm{diag}(p)-pp^{\mathsf T})x$ is the variance of the $x_i$ with weights p, which is 0 only when all components are equal, and on H this means x = 0. So Ψ, too, is smooth, symmetric and strictly convex, with its minimum only at the ball. The gradient $\psi+\varepsilon g$ is also larger for longer axes, and bounded, so the proofs of part 1 and of the first half of part 2 of Theorem 1 apply as they stand. Every shape returns to the ball, and the difference of the logarithms of any two unequal semi-axes keeps shrinking.

*(a)* Consider the path that passes through the first shape at time 0. Since $S_i=0$ and $\dot S_i<0$, we have $S_i>0$ just before and $S_i<0$ just after. As $C_i>S_i$, we have $C_i>0$ near time 0, so there is no pair just before and there is one just after. The pair comes in from the surface.

We check that this is the return of a pair that had left before. As one goes back into the past, the difference $D_i$ increases, and by (7) its rate of increase is always at least $\varepsilon\,c_\delta$ (δ being the value of $D_i$ at time 0). So $D_i$ grows without bound, and sufficiently far in the past both $C_i$ and $S_i$ are negative. Let τ be the right end of the longest interval of times, reaching back into the infinite past, on which $S_i<0$. Just before time 0 we had $S_i>0$, so τ < 0 and $S_i(\tau)=0$. Since $C_i(\tau)>0$, there was a pair just before τ, and at τ it reached the surface and vanished. Later, just before time 0, there is no pair, and at time 0 the pair returns from the surface.

*(b)* Consider the path that passes through the second shape at time 0. We first show that $S_i<0$ for all t ≤ 0. As one goes back into the past, all differences between the logarithms of the semi-axes increase, so for t ≤ 0 the ratios $r_j=l_j/l_i$ of the longer axes (j > i) are at least their values $r_j(0)$ at time 0. In (1) with s = 1, replace the factors of the shorter axes by 1 and the ratios of the longer axes by their values at time 0:

$$
A_i(1)\le\frac d2\int_0^\infty(1+y)^{-\frac{d+1}2}\prod_{j>i}\bigl(1+r_j(0)^2y\bigr)^{-\frac12}dy.
$$

There are i − 1 shorter axes, at most d − 2, and their ratios are less than 1. So $(1+y)^{-\frac{d+1}2}\le(1+y)^{-\frac32}\prod_{j<i}(1+r_j(0)^2y)^{-\frac12}$, and the right-hand side is at most the value $A_i(0)=\frac1d$ at time 0. Hence $S_i\le\frac1d-\frac1{d-1}<0$.

So for t ≤ 0 there is a pair if and only if $C_i>0$. As in (a), $C_i<0$ sufficiently far in the past. On the other hand $C_i=0$ and $\dot C_i<0$ at time 0, so $C_i>0$ just before. Let τ be the last time before time 0 at which $C_i\le0$. The pair is born at the centre at τ, persists without interruption, and at time 0 turns back to the centre and vanishes; for the root of $A_i(s)=B(s)$ tends to 0 at both times.

*Proof of 2.* Write $\hat g=\psi+\varepsilon g$. Both g and $\hat g$ have sum 0 and are larger for longer axes, so for every shape other than the ball

$$
g\cdot\hat g=\frac1d\sum_{i<j}(g_j-g_i)(\hat g_j-\hat g_i)>0.
$$

The symmetric linear map on H

$$
E=\frac{\hat g\,\hat g^{\mathsf T}}{g\cdot\hat g}+\Bigl(I-\frac{g\,g^{\mathsf T}}{|g|^2}\Bigr)
$$

satisfies $Eg=\hat g$ and is positive definite. Indeed, for x ≠ 0 both terms of $x^{\mathsf T}Ex=\frac{(\hat g\cdot x)^2}{g\cdot\hat g}+\Bigl(|x|^2-\frac{(g\cdot x)^2}{|g|^2}\Bigr)$ are at least 0. The second is 0 only when x is a multiple of g, and then the first is positive. Take small neighbourhoods of the two shapes above that avoid the ball and the shapes with equal semi-axes. Choose a smooth symmetric function 0 ≤ χ ≤ 1 that is 1 near the two shapes and their images under permutations, and 0 outside the neighbourhoods and their images. Let the inverse of the metric be $(1-\chi)I+\chi E$ on the neighbourhoods and their images, and I elsewhere. The gradient of Φ in this metric is $(1-\chi)g+\chi\hat g$. At the two shapes it is $\hat g$, so $\dot S_i<0$ at the first and $\dot C_i<0$ at the second. The components are always larger for longer axes, and the rate at which $D_i$ increases into the past is always at least $\min(1,\varepsilon)\,c_\delta$, so the rest is the same as for part 1. To show $S_i<0$ in (b) we used only that $C_i=0$ at time 0 and that the differences between the logarithms of the semi-axes keep shrinking. ∎

Neither rule of Theorem 5 looks unnatural. They are symmetric and smooth, the difference of the logarithms of any two unequal semi-axes keeps shrinking, and every shape returns to the ball. Even so, a pair that has left returns from the surface, and a pair that has been born turns back to the centre. The words "exactly once" in Theorem 2 express a property of the rule, for births and for exits alike.

\begin{center}\includegraphics[width=0.8\linewidth]{wb_en_fig3_map.pdf}\end{center}

**Figure 4.** Ways back on the map of shapes in three dimensions. The map is that of Theorem 7 of [1]; one point stands for one shape. The scale takes the length of a semi-axis, with the longest as 1, and assigns 0 to length 0, 1 to the threshold of birth, 2 to the threshold of exit and 3 to the length of the longest axis, with linear functions in between. When the scale passes 1 upwards, the pair on that axis is born at the centre; when it passes 2 upwards, the pair leaves through the surface. The colours give the number of stationary points: orange 5, blue 3, grey 1. Left: the way back of this paper. No line crosses any threshold more than once. Right: an example with a changed rule, (a) of Theorem 5 in three dimensions with λ = 10 and ε = 0.02, starting from a shape with semi-axes in the ratio of about $1:9.6\times10^{19}:4.9\times10^{20}$. The pair on the middle axis leaves at the point marked (i), returns from the surface at (ii), and leaves again at (iii). The figure is an illustration and is not used in the proofs.

**A family of rules without return.** Is the rule of this paper, then, the only one without return? It is not. For a number ρ ≥ 0 put

$$
\Phi_\rho(a)=\langle\log|L\xi|\rangle+\rho\,\langle\log|L^{-1}\xi|\rangle.
$$

The case ρ = 1 is the Φ used so far.

**Theorem 6.** Let d ≥ 3 and $0\le\rho\le\frac{121}{120}$ (for d = 3, up to $\frac{36}{35}$ is allowed). If the shape is moved on H along the negative gradient of $\Phi_\rho$, it still converges to the ball, and Proposition 1 and Theorem 2 hold as they stand. So once a pair has vanished, it never returns. For ρ ≠ 1 there appear, in every dimension, paths different from the original way back.

*Proof.* The components of the gradient on H are $g_i^{(\rho)}=\pi_i-\rho\bar\pi_i-\frac{1-\rho}d$. In differences of components the constant cancels. Since ρ ≥ 0, the components are larger for longer axes, and $g_d^{(\rho)}-g_i^{(\rho)}\ge\pi_d-\pi_i$. The components are bounded. So, with Φ replaced by $\Phi_\rho$, the proofs of part 1 of Theorem 1, of the convergence to the ball and of part 3 apply as they stand (the formula for the rate in part 2 of Theorem 1 is not claimed).

For Proposition 1, replace g in (8) by $g^{(\rho)}$. The right-hand side is at least $\sum_jw_j(\pi_j-\pi_i)-\rho\Lambda$. The estimates of the gain and of the loss Λ depend only on the shape, not on the rule.

Let d = 3. If there is no shorter axis, then Λ = 0, and the gain is positive by (10) and Lemma 1, so the result is positive for every ρ. If there is a shorter axis, the gain is greater than $\frac{27}{70}$ and Λ is less than $\frac38$. Since $\frac{27}{70}\big/\frac38=\frac{36}{35}$, the result is positive for $\rho\le\frac{36}{35}$.

For d ≥ 4 the gain is greater than $\frac{11}{24}$. The loss can be estimated slightly better: $\frac{3r(1-r^2)}{2+r}<\frac5{11}$ for 0 ≤ r ≤ 1. This is the same as $33r^3-28r+10>0$, and the minimum of the left-hand side is $10-\frac{56}3\sqrt{\frac{28}{99}}>0$ (compare the squares: $\frac{56^2\cdot28}{9\cdot99}<99<10^2$). So $\Lambda\le\frac5{11}$, and since $\frac{11}{24}\big/\frac5{11}=\frac{121}{120}$, the result is positive for $\rho\le\frac{121}{120}$.

Once Proposition 1 holds, the proof of Theorem 2 goes through unchanged.

That different paths appear is seen at a = (−u, 0, …, 0, u) with u > 0. Taking reciprocals of the semi-axes merely exchanges the shortest and the longest, so $\bar\pi_i=\pi_i$ for the axes in between. Hence for ρ = 1 these axes do not move. For ρ ≠ 1, $g_i^{(\rho)}=(1-\rho)(\pi_i-\frac1d)$, and if $e^u>d-1$ then $\pi_i\le\frac1{1+e^u}<\frac1d$, so this is not 0. From the same shape the motion goes in a different direction. The difference in direction persists when the shape is changed slightly, so the paths differ also for shapes whose semi-axes all have different lengths. ∎

Besides Proposition 1 and Theorem 2, Theorem 3 also holds for this family: replace the denominator 2 on the left of (13) by 1 + ρ, and enlarge the box accordingly.

The case ρ = 0 is included. That is, pairs never return even on the way back that does not use the side of the reciprocals at all and lowers only $\langle\log|L\xi|\rangle$. Then the velocity is $\dot a_i=\frac1d-\pi_i=\frac{1-A_i(0)}d$, written entirely in terms of the quantity that decides the birth of a pair. The range in Theorem 6 is set by the convenience of the proof; we do not claim that it is the widest. For the shortest axis Λ = 0, and the gain is positive by (10) and Lemma 1, so its pair never returns for any ρ ≥ 0. In four or more dimensions, however, ρ cannot be made arbitrarily large if this is to hold for every axis: when ρ is too large, there is a path on which the pair on the second longest axis turns back to the centre (Proposition 3 in Appendix A). Whether there is such a limit in three dimensions is not known.

Where does the difference lie between $\Psi_\lambda$ of Theorem 5 and the family of Theorem 6? In the gradient of the family, the difference between the component of the longest axis and that of a shorter axis i is at least the difference $\pi_d-\pi_i$ of their shares. By (6) the share is $\pi_i=A_i(0)/d$. Since $C_i=d\,\pi_i-\frac1d$, the threshold of the birth of a pair is exactly $\pi_i=\frac1{d^2}$. This link sustains the side of the gain. With $\Psi_\lambda$ only the shortest axis grows fast, and the side of the gain almost disappears.

## 8 Relation to earlier work

To the author's knowledge, no study has been found that follows the life of pairs of stationary points along this way back. The search was limited, and we do not claim that none exists. We describe neighbouring work under five headings.

**Φ measures a bias in direction.** Stretch a uniform point ξ of the unit sphere by L, and look only at its direction ζ = Lξ/|Lξ|. The longer and thinner the ellipsoid, the more the directions lean towards the long axes. The distribution of ζ is called the angular central Gaussian distribution [6], and its density with respect to the uniform measure is

$$
f(\zeta)=\frac1{(l_1\cdots l_d)\,|L^{-1}\zeta|^d}.
$$

Since $|L^{-1}\zeta|=1/|L\xi|$, the relative entropy of the biased distribution with respect to the uniform one is $\mathbb E\log f(\zeta)=d\,\langle\log|L\xi|\rangle-\log(l_1\cdots l_d)$. Conversely, the relative entropy of the uniform distribution with respect to the biased one is $-\langle\log f(\xi)\rangle=d\,\langle\log|L^{-1}\xi|\rangle+\log(l_1\cdots l_d)$. Their sum is exactly dΦ. In other words, dΦ is the symmetrised relative entropy of the two distributions. The way back is the path along which this bias decreases fastest when shapes are measured by the logarithms of the semi-axes. On shapes normalised so that the product of the semi-axes is 1, $d\,\Phi_\rho$ (Theorem 6) is the sum of the two relative entropies in the proportion 1 : ρ, and ρ = 0 corresponds to one of them alone. Moreover, with this normalisation the second term of (3) has the same form as the function that is minimised in maximum likelihood estimation for the angular central Gaussian distribution [6] and in Tyler's estimation of the shape of scatter [7]. That the relative entropy of angular central Gaussian distributions can be written as the mean of the logarithm of a quadratic form is found also in Habib Zadeh and Hosseini [19].

Both terms of Φ are convex functions of a well-known kind. Auderset, Mazza and Ruh [17] studied maximum likelihood estimation for the angular central Gaussian distribution as a whole, using convexity on the space of positive definite symmetric matrices of fixed volume (Appendix B). The same authors state in [18] that the negative log-likelihood, the function to be minimised, is a Busemann function of this symmetric space. The two terms of Φ correspond to this function with the uniform distribution on the sphere as data and with the matrices $L^2$ and $L^{-2}$. From this point of view it is natural that Φ is convex and that its gradient flow tends to the ball, its only minimum. We proved Theorem 1 directly because later proofs use the formula for the rate and the estimate (7) of the differences between axes. The main result of this paper is not the return to the ball but the life of the pairs on the way.

Φ can also be read as a quantity of products of matrices. Insert independent uniform rotations $O_1,O_2,\dots$ between copies of L and form the product $LO_n\cdots LO_1$. Fix a nonzero vector in advance. Its direction is mixed uniformly at every step, so the increments of the logarithm of its length are independent, identically distributed and bounded. Hence, with probability 1, their mean tends to ⟨log|Lξ|⟩ per step. Applying this to the d unit vectors along the coordinate axes at once shows that the norm of the product grows at the same rate (the norm is at most $\sqrt d$ times the largest stretching of these d vectors). So this is the largest Lyapunov exponent (for the computation in this case see Cohen–Newman [16]; for the general theory, [8]). Since $(LO)^{-\mathsf T}=L^{-1}O$, taking inverse transposes shows that the smallest Lyapunov exponent is −⟨log|$L^{-1}$ξ|⟩. So Φ is the difference between the largest and the smallest Lyapunov exponent.

**Demagnetizing factors.** The share $\bar\pi_i$ on the side of the reciprocals is a quantity long known in the theory of magnets. Replacing $l_j$ by $l_j^{-1}$ in (6) and rearranging,

$$
\bar\pi_i=\frac{l_1\cdots l_d}2\int_0^\infty\frac{du}{(l_i^2+u)\sqrt{(l_1^2+u)\cdots(l_d^2+u)}}.
$$

In three dimensions this is the demagnetizing factor of a uniformly magnetised ellipsoid along the i-th axis (in units in which the sum is 1) [9]. For d ≥ 3, write $\mathcal N$ for the Newtonian potential of a uniform ellipsoid Ω in the convention of [4]. Then inside Ω

$$
\mathcal N(x)=\mathcal N(0)-\frac12\sum_{i=1}^d\bar\pi_i\,x_i^2
$$

(Di Fratta [4], Theorem 2.1). So $\bar\pi_i$ is minus the second derivative of $\mathcal N$ in the direction of the i-th axis. In this paper we call this integral the demagnetizing factor in every dimension. The share $\pi_i$ is the demagnetizing factor of the ellipsoid whose semi-axes are the reciprocals. So on the way back (5) an ellipsoid changes its shape according to the difference between its own demagnetizing factors and those of the reciprocal ellipsoid. We found no flow of shapes with demagnetizing factors as velocities within the range of our search.

**Flows towards balls and ellipsoids.** Geometric flows that move convex surfaces have been studied extensively. Under mean curvature flow a convex surface shrinks to a point, and its shape tends to a sphere [10]. Under the affine normal flow a convex surface shrinks to a point and, after rescaling, tends to an ellipsoid [11]. Under this flow an ellipsoid shrinks without changing its shape, so it does not return to a ball. There are also studies that move shapes with finitely many variables. As a model of wearing stones, Domokos and Gibbons [15] studied an ordinary differential equation for the three side lengths of the box around a stone. The curvature is taken from the ellipsoid inscribed in the box. For the model in which the worn stone and the stones that hit it have the same shape and size, they state that every shape tends to a sphere, and that with friction the shape may settle at one that is not a sphere. So this paper is not the first to treat a flow with finitely many variables under which shapes tend to a sphere. The way back of this paper is moved by a different rule: the volume is constant and the motion is determined by the gradient of Φ. Stationary points inside the shape are not treated in [15].

**How the number of critical points changes.** Domokos [5] studied how the number of critical points changes while the shape moves. Along flows determined by curvature, he considered the critical points of the distance from a fixed point measured on a curve, and showed that their number changes monotonically under the assumption that only generic bifurcations occur. For surfaces this monotonicity does not hold as it stands, and the result is a weaker one under probabilistic assumptions. Both the quantity and the flow differ from ours. In [5] the critical points of a distance on the boundary are counted; here we count the stationary points of a quantity defined for interior points. Moreover, in this paper the total number of stationary points is not monotone; it goes up and down (Figure 3). What runs one way is the life of the pair on each axis. The theorem that the number of zeros of a solution of a parabolic equation in one dimension does not increase under suitable boundary conditions [12] is also a result of the type "once vanished, never returns". The proofs of this paper do not use it.

**Counting.** Counting orders of births and deaths by the Catalan numbers, as for arrangements of brackets, is done in topological data analysis as well [13]. Closer still are the ways of joining 2n points in twos such that no couple lies inside another (nonnesting matchings). It is well known that their number, too, is the Catalan number (Stanley [14]). When no two times coincide, the orders in which, of any two pairs, the one born earlier leaves earlier correspond exactly to these. What this paper adds is that on the way back of ellipsoids the pairs leave in the order in which they were born, and that all the permitted orders, including those with simultaneous events, do occur.

## 9 Scope and open problems

**What is shown.** For ellipsoids of fixed volume and the way back along the negative gradient of the central value Φ: the convergence to the ball and its rate (d ≥ 2); that a pair is born exactly once and leaves exactly once, that its fraction from the centre keeps increasing, and the number of orders and their realisation (d ≥ 3); the case of semi-axes of equal length; and the solution in the plane. When the rule is changed: in every dimension from three upwards there are examples in which a pair returns from the surface and in which it turns back to the centre, and there is a family of rules without return.

**What is not shown.**

- *Which rules are without return.* We have given one sufficient family; a necessary and sufficient condition is not known.
- *Convex bodies other than ellipsoids.* The shape was moved within the family of ellipsoids. This is not a flow in the space of all convex bodies.
- *Angles measured by another function.* Both the stationary points and the way back are those obtained when the angle is measured by −log cos θ.

**Open problems.**

1. How large is the set of rules under which pairs never return? In the family of Theorem 6, how large can ρ be? In four or more dimensions there is an upper limit (Proposition 3 in Appendix A), but its value is not known. In three dimensions it is not even known whether there is a limit.
2. What happens if the angle is measured by θ²? In three dimensions, for the range of shapes treated in [3], both the possible numbers of stationary points and the axes on which pairs appear are the same as for −log cos θ [2]. Is it true along the way back, too, that pairs never return?
3. What is the flow between the stationary points inside one ellipsoid? How does its structure change along the way back?

## Appendix A. When ρ is too large

We show that in four or more dimensions pairs do turn back in the family $\Phi_\rho$ of Theorem 6 when ρ is too large. Words are used as in Section 7.

**Proposition 3.** Let d ≥ 4. If ρ is large enough, then among the paths along the negative gradient of $\Phi_\rho$ there is one on which the pair on the second longest axis is born at the centre and later turns back to the centre and vanishes.

*Proof.* Let i = d − 1. Take $l_i=1$, let R be the length of the longest axis, and let the remaining d − 2 axes all have length r < 1. The computation involves only ratios, so the product of the semi-axes is normalised to 1 at the end. For R = 1 we have $C_i>0$, for R → ∞ $C_i\to-\frac1d$, and $\partial_RC_i=-\frac{d\,W_d}{2R}<0$, so there is exactly one R = R(r) with $C_i=0$. If R is held fixed and r → 0, then $A_i(0)\to\frac d{1+R}$. Using this for R on either side of $R_0=d^2-1$ we see that $R(r)\to R_0$. With the weights $w_j=W_j/W_i$ at s = 0 put

$$
M=\sum_jw_j(\bar\pi_j-\bar\pi_i).
$$

If g in (8) is replaced by $g^{(\rho)}$, then $\dot C_i$ has the same sign as $\sum_jw_j(\pi_j-\pi_i)-\rho M$. So it is enough to find one small r for which M > 0.

Let r → 0 and write $\ell=r^2\log\frac1{r^2}$. The integrand of $W_1$ for a short axis is at most $r^2y$ for 0 ≤ y ≤ 1 and at most $\frac1{Ry^2}$ for $y\ge r^{-2}$; these two contributions are $O(r^2)$. For 1 ≤ y ≤ $r^{-2}$ the integrand is $\frac{r^2}{Ry}\bigl(1+O(\frac1y+r^2y)\bigr)$, and the contribution of the error is again $O(r^2)$. So $W_1=\frac{\ell}{R(r)}+O(r^2)$. Both $W_i$ and $W_d$ tend to positive values. From $\sum_j\bar\pi_j=1$,

$$
W_iM=W_1\bigl\{1-(d-1)\bar\pi_i-\bar\pi_d\bigr\}+W_d(\bar\pi_d-\bar\pi_i).
$$

Here $\bar\pi_i$ is

$$
\bar\pi_i=\frac12\int_0^\infty(1+u)^{-\frac32}\Bigl(1+\frac u{r^2}\Bigr)^{-\frac{d-2}2}\Bigl(1+\frac u{R^2}\Bigr)^{-\frac12}du,
$$

and $\bar\pi_d$ is the same with the integrand multiplied by $\frac{1+u}{R^2+u}$.

*d ≥ 5.* The substitution $u=r^2v$ shows that $\bar\pi_i$ and $\bar\pi_d$ are $O(r^2)$, so $W_iM=\frac{\ell}{R(r)}+O(r^2)$.

*d = 4.* Both integrands are $\frac{r^2}{r^2+u}$ times a bounded function that can be expanded to first order near u = 0 and is $O(u^{-2})$ far away. Its values at u = 0 are 1 and $\frac1{R^2}$, so $\bar\pi_i=\frac{\ell}2+O(r^2)$ and $\bar\pi_d=\frac{\ell}{2R(r)^2}+O(r^2)$. By the computation in the proof of Lemma 2, $W_d\to\frac{2R_0}{(1+R_0)^2}$. Hence

$$
\frac{W_iM}{\ell}\ \longrightarrow\ \frac1{R_0}-\frac{2R_0}{(1+R_0)^2}\cdot\frac12\Bigl(1-\frac1{R_0^2}\Bigr)=\frac2{R_0(R_0+1)}>0.
$$

In either case M > 0 if r is small enough. Fix such an r and take ρ large; then $\dot C_i<0$ at this shape. Shift the lengths of the short axes slightly and adjust R again so that $C_i=0$; the inequality persists, so it holds for a shape whose semi-axes all have different lengths. On the paths of $\Phi_\rho$, too, the differences between the logarithms of the semi-axes keep shrinking, and $D_i$ grows without bound into the past (proof of Theorem 6). So the proof of (b) of Theorem 5 applies as it stands. ∎

## Appendix B. Why shapes are measured by the logarithms of the semi-axes

Fix the centre and the volume, and consider ellipsoids whose axes may also turn. Represent them as $\{x:x^{\mathsf T}Q^{-1}x\le1\}$ with positive definite symmetric matrices Q (det Q = 1); for shapes with aligned axes $Q=L^2$. The set of all these is the symmetric space SL(d)/SO(d). A Riemannian metric (an inner product at each point) that does not change under any volume-preserving linear map is unique on it up to a positive constant factor, and it is

$$
ds^2=\frac14\,\mathrm{tr}\bigl(Q^{-1}dQ\,Q^{-1}dQ\bigr).
$$

On the shapes with aligned axes this becomes $\sum_ida_i^2$.

A shape with aligned axes does not change when the coordinate axes are reflected one at a time. Neither Φ nor the metric above changes under these reflections, so neither does the gradient. Hence, even if the gradient is taken on the whole space, it has no component that turns the axes. In other words, the way back is also the gradient flow, with respect to the natural metric, on the space of all ellipsoids with their directions included.

## Process and AI disclosure

This research was carried out by one author and several AI systems with separate roles. The author posed the question, chose the subject of the return to the ball and the title, and decided which results to adopt; the author is responsible for the content. Design, checking and audit were assigned to AIs in separate conversations. The author calls this way of working the AI-I-AI Verification Cycle.

- **Design** (ChatGPT Codex, GPT-6.3 Astra, OpenAI): the proof in all dimensions. Proposition 1 and its proof, the counting of the orders and their realisation, and the original three-dimensional examples in which a pair returns from the surface when the function or the metric is changed are due to it.
- **Checking** (Claude Code, Claude Opus 5.6, Anthropic): before opening the design document (according to its own statement), this role derived its own answer from the definitions alone and recorded it. It then checked the design document line by line. This role was carried out in two conversations: the first covers the answer, the check of the design and the reading of draft v0.2, the second the later checks of drafts v0.3 and v0.6.
- **Audit** (Claude, Claude Opus 5.6, Anthropic): trial computations, request texts, audit of the design, drafting of this manuscript, and figures.
- **Literature** (Perplexity): search for earlier work. The audit role checked the bibliographic data against registries. The passages cited were read directly in the originals for [4], [5] and [13]; the checking role read the arXiv versions. For [15] and [18] the audit role checked them through automatic summaries of the arXiv versions. After draft v0.13 the audit role searched again with other words and added [17]–[19]. The other references were checked only as far as their abstracts or their descriptions in other works.
- **Outside readers** (Gemini, Google; Copilot, Microsoft): Gemini read draft v0.12 throughout and reported that it had found no errors. Copilot read draft v0.15 and reported that it had found no concrete errors, but that it could not guarantee correctness because it had not rederived all the proofs. Both pointed out places where more explanation was needed, and it was added.

Before opening the design, the checking role and the audit role had separately arrived at the "easy case" of Section 4. For the remaining case, axes that cross a threshold while they shrink, neither had found a proof; both had only numerical indications. It was the design role that proved it. Proposition 2 and Theorem 6 were added and proved by the design role after reading version 0.2 of the draft, and were verified by the audit role and the checking role. After reading version 0.7, the design role strengthened Proposition 2 to a necessary and sufficient condition, and the audit role verified this. The proof in all dimensions that "different paths appear" in Theorem 6 is due to the checking role. The end of Section 4 in version 0.2 contained an error about signs near the ball: the audit role had dropped one of the conditions in the design document. The design role and the checking role each gave a counterexample, and it was corrected. The audit role also wrote the manuscript, so the audit is not independent of the manuscript. A Claude (Anthropic) in another conversation also read version 0.7 and proposed the explanation of the metric and the extension of Theorem 5 to all dimensions and to the side of the centre. It also read version 0.9, found one gap in the proof of (b) of Theorem 5, and supplied both the way to close it and Proposition 3. The audit role recomputed these by hand. The same conversation also checked the strengthened Proposition 2, which it had not proposed: it proved the part on the sign by another route and checked the proof in the manuscript line by line. It had, however, read this proof in an earlier version. The design role, which had not proposed this extension or Proposition 3, also checked Theorem 5, Proposition 3 and the account of the metric (now Appendix B) line by line, supported the conclusions, and pointed out shortcomings in the definitions of words and in the way the estimates were written. These, too, were corrected. All these are internal checks, and we do not count them as external refereeing. The paper has not been externally refereed. This English version was translated from the approved Japanese text by the audit role. It was checked against the Japanese text by the design role and by the Claude in another conversation mentioned above, separately.

AI systems are not authors.

## Data and code

Repository: <https://github.com/cotaxxxx/bg-triaxial-family>

| Item | commit |
|:-------------------------------|:---------------------------------------------|
| request for the design | `3b360b240f9fd37261e4b2e6109a72ded8cf696c` |
| design (proof in all dimensions) | `86f4104369d00343b76dd7704a72d87c55b8ad21` |
| answer of the checking role, recorded before opening the design | `1c5252bb9a1b0844517946557ac299436664f3a6` |
| independent check of the design | `17de6a1a4f26d2930e851d795ca29ed3a1f5183c` |
| review of draft v0.2 by the design role, with the proofs of Proposition 2 and Theorem 6 | `a76ab930b29f5d75fa4bc73dc10f2d498f31c3af` |
| check of Proposition 2, Theorem 6 and the text by the checking role | `9c335173c2f99dd34246a052b59ae64321b13366` |
| check of Section 8 of draft v0.6 by the checking role | `25b15dd964aeb9c2f8fed47ebcc037e3d46a3854` |
| review of draft v0.2 by the checking role | `e9a2619a94f9077a6b04d63646a113199cdea222` |
| review of draft v0.7 by the design role, with the proof of the stronger Proposition 2 | `691eef3996083862c69b34fa2e48ed1ce0bf38bb` |
| remarks on draft v0.9 by a Claude in another conversation, with the proof of Proposition 3 | `fb55a86c6ae134b456dce42adaf304bcd3ed2dc3` |
| check of the stronger Proposition 2 by the same Claude in another conversation | `bde58e111b5f3a08a9a80af4cf3c660025711786` |
| check of Theorem 5, Proposition 3 and the metric in draft v0.10 by the design role | `506e715b1f8d006780ba916bc8ec29bedc52103b` |
| code of the figures (en/figures_en.py) | `0eaee8ab74ed57b2ec57012130f57fd684e5e073` |

No computer calculation is used in the proofs. Only the figures, and the one sentence marked "Numerically" after Proposition 2, come from floating-point computation.

\begin{flushright}
Experimental Engineer\\
DAYBREAK project\\
Katsushi Furuta
\end{flushright}

## References

[1] K. Furuta, *Two More Points Each Time, Still One Island: Stationary Points of Ellipsoids in Every Dimension, and the Shapes with the Most of Them*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25767533

[2] K. Furuta, *The Ruler That Untangles: Measure the Angle by a Logarithm, and the Stationary Points of an Ellipsoid Can Be Counted by Hand*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25734612

[3] K. Furuta, *One, Three, Five, and Nothing Outside: Stationary Points of an Angle Energy on Triaxial Ellipsoids*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25695235

[4] G. Di Fratta, The Newtonian potential and the demagnetizing factors of the general ellipsoid, *Proc. R. Soc. A* 472 (2016), 20160197. doi:\allowbreak{}10.1098/rspa.2016.0197

[5] G. Domokos, Monotonicity of spatial critical points evolving under curvature-driven flows, *J. Nonlinear Sci.* 25 (2015), 247–275. doi:\allowbreak{}10.1007/s00332-014-9228-3

[6] D. E. Tyler, Statistical analysis for the angular central Gaussian distribution on the sphere, *Biometrika* 74 (1987), 579–589. doi:\allowbreak{}10.1093/biomet/74.3.579

[7] D. E. Tyler, A distribution-free M-estimator of multivariate scatter, *Ann. Statist.* 15 (1987), 234–251. doi:\allowbreak{}10.1214/aos/1176350263

[8] H. Furstenberg, Noncommuting random products, *Trans. Amer. Math. Soc.* 108 (1963), 377–428. doi:\allowbreak{}10.1090/S0002-9947-1963-0163345-0

[9] J. A. Osborn, Demagnetizing factors of the general ellipsoid, *Phys. Rev.* 67 (1945), 351–357. doi:\allowbreak{}10.1103/PhysRev.67.351

[10] G. Huisken, Flow by mean curvature of convex surfaces into spheres, *J. Differential Geom.* 20 (1984), 237–266. doi:\allowbreak{}10.4310/jdg/1214438998

[11] B. Andrews, Contraction of convex hypersurfaces by their affine normal, *J. Differential Geom.* 43 (1996), 207–230. doi:\allowbreak{}10.4310/jdg/1214458106

[12] S. Angenent, The zero set of a solution of a parabolic equation, *J. Reine Angew. Math.* 390 (1988), 79–96. doi:\allowbreak{}10.1515/crll.1988.390.79

[13] M. K. Chung, H. Ombao, Lattice paths for persistent diagrams, in: *Interpretability of Machine Intelligence in Medical Image Computing, and Topological Data Analysis and Its Applications for Medical Data*, Lecture Notes in Computer Science 12929, Springer, 2021, 77–86. doi:\allowbreak{}10.1007/978-3-030-87444-5_8

[14] R. P. Stanley, *Catalan Numbers*, Cambridge University Press, 2015. doi:\allowbreak{}10.1017/CBO9781139871495

[15] G. Domokos, G. W. Gibbons, The evolution of pebble size and shape in space and time, *Proc. R. Soc. A* 468 (2012), 3059–3079. doi:\allowbreak{}10.1098/rspa.2011.0562

[16] J. E. Cohen, C. M. Newman, The stability of large random matrices and their products, *Ann. Probab.* 12 (1984), 283–310. doi:\allowbreak{}10.1214/aop/1176993291

[17] C. Auderset, C. Mazza, E. A. Ruh, Angular Gaussian and Cauchy estimation, *J. Multivariate Anal.* 93 (2005), 180–197. doi:\allowbreak{}10.1016/j.jmva.2004.01.007

[18] C. Auderset, C. Mazza, E. A. Ruh, Grassmannian estimation, arXiv:0809.3697 (2008).

[19] P. Habib Zadeh, R. Hosseini, Expected logarithm of central quadratic form and its use in KL-divergence of some distributions, *Entropy* 18 (2016), 278. doi:\allowbreak{}10.3390/e18080278

\newpage

## Title and abstract in Japanese

\begingroup\jafont\XeTeXlinebreaklocale "ja"\XeTeXlinebreakskip=0pt plus 1pt

**球への帰り道**

**楕円体の停留点の対は、一度消えたら、もう戻らない**

楕円体の内部の点から表面を見回し、視線と表面の法線との角 θ を、関数 −log cos θ で測って、錐の体積を重みに平均する。先の論文では、この量の停留点を、すべての次元の楕円体で決めた。半軸の長さがすべて違うとき、停留点は、中心と、軸の上の一対ずつである。最長軸に対はなく、ほかの軸は、形によって、対を持ったり持たなかったりする。

本論文では、楕円体の形のほうを動かす。中心での値は、形が球のときにだけ 0 になり、ほかの形では正である。体積を一定に保ち、この値がいちばん速く下がる向きに形を変えていくと（形の隔たりは、半軸の対数で測る）、どの楕円体も球へ帰る。

この道を、過去と未来の両方へ延ばす。三次元以上で半軸の長さがすべて違うとき、最長軸を除くどの軸でも、対は中心から一度だけ生まれ、表面へ一度だけ抜けて消える。一度消えた対は、もう戻らない。対がある間、中心からの距離を、その時の半軸の長さで割った割合は、増え続ける。距離そのものは、三次元の中間軸の対では、抜ける直前に減ることがある。減るのは、中間軸が、ほかの二本の幾何平均より長いとき、そのときに限る。軸の間の順番も決まる。生まれるのも、抜けるのも、長い軸からである。まだどの軸の対も生まれていない形から始めるとき、初めの形を変えて得られる、誕生と退出の並び方は、同時に起こる場合を除いて、第 d − 1 カタラン数だけある。三次元では 2 通り、四次元では 5 通り、五次元では 14 通りで、そのすべてが実際に起こる。

これは、球へ帰りさえすれば必ず成り立つ、というものではない。帰り道の規則を替えると、対称で、必ず球へ帰る規則でも、一度抜けた対が表面から戻ることや、生まれた対が中心へ引き返すことがある。一方、対が戻らない規則は、本論文のものだけではなく、それを含むひと続きの一族がある。平面では、円にどれだけ近づいても、対は残る。定理の証明に、数値の計算は使っていない。

\endgroup
