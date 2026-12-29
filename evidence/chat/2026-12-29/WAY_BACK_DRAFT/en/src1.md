---
title: "The Way Back to the Ball"
subtitle: "Once a Pair of Stationary Points of an Ellipsoid Vanishes, It Never Returns"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "VERSIONPLACEHOLDER · 30 December 2026 · DOIPLACEHOLDER"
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

@@1.

Here θ is the angle between the line of sight from the point Lq to Lξ and the outward normal there. With respect to the uniform measure on the unit sphere, k is the density of the share of the volume taken by the thin cone that spreads from the point to the surface. Stationary points are counted in the open interior |q| < 1.

We list the results of [1] that we use (Lemma 2 and Theorem 2 of [1]; Theorem 4 of [1] when some semi-axes have equal length). Let i be the number of an axis, and for 0 ≤ s ≤ 1 put

@@2

@@3.

The sign that matters at the centre is that of $C_i$, and the one that matters at the surface is that of $S_i$.

- The point on the i-th axis at the fraction $\sqrt s$ from the centre is stationary if and only if $A_i(s)=B(s)$ (0 < s < 1). The function B is continuous and strictly increasing, with B(0) = 1/d and B(1) = 1/(d − 1). The function $A_i(s)$ is continuous and non-increasing in s.
- Hence there is a pair on the i-th axis if and only if $C_i>0>S_i$, and then there is exactly one. Moreover $S_i<C_i$.
- If $l_i<l_j$, then $C_i<C_j$ and $S_i<S_j$. For the longest axis $C_d>0$ and $S_d\ge\frac{d-2}{2(d-1)}$, and there is no pair on the longest axis.
- If any one of the ratios $l_j/l_i$ (j ≠ i) grows without bound, then $A_i(0)$ and $A_i(1)$ tend to 0.
- If all semi-axes have different lengths, the centre and these pairs are the only stationary points.

**The quantity for shapes.** We describe a shape by the logarithms of its semi-axes, $a_i=\log l_i$. To keep the volume constant is to keep the sum $a_1+\cdots+a_d$ constant. Uniform scaling does not change the stationary points, so we take the sum to be 0 and write $H=\{a:\sum_ia_i=0\}$. At the centre q = 0 we have k = 1, so the value at the centre is

@@4.

By the Cauchy–Schwarz inequality $|L\xi|\,|L^{-1}\xi|\ge|\xi|^2=1$, hence Φ ≥ 0. Equality holds for almost every ξ only when all semi-axes are equal. So on H the only shape with Φ = 0 is the ball (a = 0). There is another reading of Φ, as the size of a bias in direction (Section 8).

**The way back.** On H we move the shape along the negative gradient of Φ with respect to the ordinary inner product:

@@5.

The dot is the derivative with respect to the time t.

The distance between the logarithms of the semi-axes is used not only because it makes the formulas simple. On the set of all ellipsoids whose axes may also turn there is essentially only one natural way to measure, and on the shapes with aligned axes it becomes the distance between the logarithms of the semi-axes (Appendix B). The proofs do not use this fact.

We write out the gradient. Let the **share** of the i-th axis be

@@6.

The former is the share in the original ellipsoid, the latter the share in the ellipsoid whose semi-axes are the reciprocals. Each family of shares sums to 1. Differentiate (3): the derivative of $\langle\log|L\xi|\rangle$ with respect to $a_i$ is $\pi_i$, and that of $\langle\log|L^{-1}\xi|\rangle$ is $-\bar\pi_i$. Hence

@@7.

The shares can be written with the quantities of [1]. Let ξ be the direction of a standard normal vector Z, write the denominator as $\frac1b=\frac12\int_0^\infty e^{-bu/2}du$, and take the mean:

@@8.

The second equality is the substitution $y=ul_i^2$. The share $\bar\pi_i$ is obtained from (6) by replacing every $l_j$ by $l_j^{-1}$.

The longer the axis, the larger $\pi_i$ and the smaller $\bar\pi_i$. So $g_i$ is larger for longer axes: on the way back, longer axes shrink relative to shorter ones.

## 3 The way back always converges to the ball

**Theorem 1.** Let d ≥ 2.

1. From every point of H, the solution of (4) exists for all time, past and future. The volume is constant. The order of the lengths of the semi-axes is preserved, and equal lengths stay equal. Unless the shape is a ball, Φ strictly decreases, and so does the difference $|a_i-a_j|$ for any two axes of different lengths.
2. As t → ∞ the shape tends to the ball. Put γ = 4/(d + 2). For every solution starting from a shape other than the ball there is a nonzero vector v with

@@9

3. Put $D_i=a_d-a_i$. If δ > 0 and $D_i\ge\delta$, then

@@10.

Hence, if $l_i<l_d$, then $D_i$ grows without bound as one goes back into the past.

*Proof.* Part 1. The right-hand side of (5) is smooth in a, and $|g_i|\le1$, so the solution exists for all time. The volume is constant because $\sum g_i=0$. If $l_i=l_j$, then $g_i=g_j$; so by uniqueness of solutions equal axes stay equal, and the order of different axes is never exchanged. If $l_i<l_j$, then $g_i<g_j$, so $a_j-a_i$ strictly decreases. Finally $\dot\Phi=-\sum g_i^2$, which is always negative unless the shape is a ball.

Part 2. The width $a_d-a_1$ decreases. Since the sum is 0, a is bounded. Suppose the limit of the width were positive. The shapes with ordered semi-axes whose width lies between this limit and the initial width form a compact set, on which $g_d-g_1$ has a positive lower bound. So the width would decrease without bound, a contradiction. Hence a → 0.

The rate is determined by the second derivative of Φ at the ball. With $p_i=l_i^2\xi_i^2/\sum_jl_j^2\xi_j^2$, the Hessian matrix of $\langle\log|L\xi|\rangle$ is $2\langle\mathrm{diag}(p)-pp^{\mathsf T}\rangle$. At the ball $p_i=\xi_i^2$, and $\langle\xi_i^2\rangle=\frac1d$, $\langle\xi_i^2\xi_j^2\rangle=\frac1{d(d+2)}$ for i ≠ j, $\langle\xi_i^4\rangle=\frac3{d(d+2)}$, so on H it is multiplication by 2/(d + 2). The second term of (3) contributes the same, and together they give γ. Since Φ(−a) = Φ(a), there are no cubic terms, and $g(a)=\gamma a+O(|a|^3)$. It follows first that a tends to 0 faster than $e^{-\gamma t/2}$. Next, from $\frac d{dt}\log|a|=-\gamma+O(|a|^2)$, the quantity $e^{\gamma t}|a|$ converges to a positive value. Finally, integrating $\frac d{dt}(e^{\gamma t}a)=O(e^{-2\gamma t})$ gives the formula.

Part 3. We have $-\dot D_i=g_d-g_i\ge\pi_d-\pi_i$. The shares depend only on ratios, so we may take $l_d=1$. Taking the difference in (6),

@@11.

Insert $l_i\le e^{-\delta}$. As one goes back into the past $D_i$ increases, so its rate of increase always stays above a fixed positive number. ∎

## 4 Once a pair has vanished, it never returns

The pair on the i-th axis is born when $C_i$ passes from negative to positive, and leaves through the surface when $S_i$ passes from negative to positive. So, to show that a pair never returns, it is enough to show that $C_i$ and $S_i$ are always increasing when they pass through 0.

**Theorem 2.** Let d ≥ 3, and let all semi-axes have different lengths. Extend the way back both into the past and into the future. For every axis i except the longest the following hold.

1. Each of $C_i$ and $S_i$ is 0 exactly once, and there it passes from negative to positive. $C_i$ comes first.
2. There is a pair on the i-th axis exactly at the times strictly between these two. The pair is born at the centre exactly once and leaves through the surface exactly once.
3. While the pair exists, its fraction $\sqrt{s_i}$ from the centre strictly increases, running from 0 to 1.

So once a pair has vanished, it never returns. The core is the following proposition.

**Proposition 1.** Let d ≥ 3 (some semi-axes may have equal length). If $S_i\le0$, then for every s in [0, 1] the derivative along the way back, with s held fixed, satisfies

@@12.

If $C_i=0$, then $S_i<C_i=0$. So Proposition 1 can be used both where $C_i$ becomes 0 and where $S_i$ becomes 0. The point is that a single inequality settles both events.

### The easy case first

If the i-th axis is not shrinking at the moment ($\dot a_i\ge0$), the reason is short. $A_i(s)$ depends only on the ratios $l_j/l_i$ and decreases in each $l_j$ (j ≠ i). Put $\widetilde W_j=-\partial A_i(s)/\partial a_j>0$ (the derivative is taken coordinate by coordinate, before imposing the condition that the sum is 0). Then

@@13.

The longer the axis, the larger $\widetilde W_j$ (see (9) below) and the smaller $\dot a_j=-g_j$. These are two sequences ordered in opposite directions, so by Chebyshev's sum inequality $\sum_{j\ne i}\widetilde W_j\dot a_j$ is at most the sum of the $\widetilde W_j$ times the mean of the $\dot a_j$ (j ≠ i). Since the volume is constant, this mean is $-\dot a_i/(d-1)$. Hence

@@14,

and the right-hand side is positive if $\dot a_i>0$. If $\dot a_i=0$ and the shape is not a ball, the inequality is strict, so $\partial_tA_i(s)>0$ in this case too. For if the remaining axes all had the same length, their velocities would all be equal, and as the sum is 0, all velocities would be 0. But axes of different lengths have different velocities, so this contradicts the shape not being a ball. So the remaining axes are not all of the same length, and the sum inequality is strict. The shortest axis always grows unless the shape is a ball. This already shows that the pair on the shortest axis never returns.

What remains is an axis that crosses a threshold while it shrinks. This really happens when there are other, much shorter axes. The short axes grow fast, and so work against the shrinking of the ratios seen from the i-th axis. We show with explicit numbers that this loss is smaller than the gain that comes from the long axes. Two preparations are needed.

### First preparation: while $S_i\le0$, $A_i(0)$ is small

**Lemma 1.** If d ≥ 3 and $S_i\le0$, then $A_i(0)<\frac7{10}$ for d = 3, and $A_i(0)<\frac{13}{24}$ for d ≥ 4.

*Proof.* Put $r_j=l_j/l_i$, $\kappa=\frac d2-1$ and

@@15.

By (1), $A_i(0)/d=\int f\,dy=\pi_i$ and $A_i(1)/d=\int f\,(1+y)^{-\kappa}dy$.

For comparison consider $f_\sigma(y)=\frac12(1+y)^{-3/2}(1+\sigma^2y)^{-1/2}$, in which only one other axis is left. Since $\int f_\sigma\,dy=1/(1+\sigma)$, we can take σ > 0 so that this equals $\pi_i$. As d ≥ 3, Q contains at least two positive $r_j$, so $(Q(y)-1)/y$ is strictly increasing and grows without bound. The inequality $f<f_\sigma$ is the same as $(Q(y)-1)/y>\sigma^2$. Since f and $f_\sigma$ have the same integral, the difference $f-f_\sigma$ changes sign exactly once, from positive to negative. Let η be the value of $(1+y)^{-\kappa}$ at the point of change. Then $(f-f_\sigma)\bigl((1+y)^{-\kappa}-\eta\bigr)\ge0$, and integration gives

@@16.

We compute the right-hand side by the substitution $\sqrt{(1+\sigma^2y)/(1+y)}=1+(\sigma-1)v$ (to be read as a limit when σ = 1). With $\pi=1/(1+\sigma)$ we have $f_\sigma\,dy=\pi\,dv$ and $\frac1{1+y}=(1-v)(1+(1-2\pi)v)$, so the right-hand side is

@@17.

Since $f_\sigma$ decreases with σ, $\pi J(\pi)$ is strictly increasing in π.

Let c be 7/10 for d = 3 and 13/24 for d ≥ 4, and put $\pi_0=c/d$. It is enough to show $c\,J(\pi_0)>\frac1{d-1}$. For if $\pi_i\ge\pi_0$, then $A_i(1)\ge d\,\pi_0J(\pi_0)=c\,J(\pi_0)>\frac1{d-1}$, contrary to $S_i\le0$.

- d = 3: $1-2\pi_0=\frac8{15}$ and κ = 1/2. The square root is concave, so comparing the two ends gives $\sqrt{1+\frac8{15}v}\ge1+\frac v5$. Hence $J(\pi_0)\ge\frac23+\frac4{75}=\frac{18}{25}$, and $\frac7{10}\cdot\frac{18}{25}=0.504>\frac12$.
- d = 4: κ = 1, $J(\pi_0)=\frac{2-\pi_0}3$ and $\pi_0=\frac{13}{96}$. Since $\frac{13}{24}\bigl(2-\frac{13}{96}\bigr)=\frac{2327}{2304}>1$, we get $c\,J(\pi_0)>\frac13$.
- d ≥ 5: $1-2\pi_0\ge\frac35$ and $\kappa\ge\frac32$. By Bernoulli's inequality $J(\pi_0)\ge\frac2d\bigl(1+\frac35\cdot\frac\kappa{\kappa+2}\bigr)\ge\frac{88}{35d}$. Since $\frac{13}{24}\cdot\frac{88}{35}>\frac54\ge\frac d{d-1}$, we get $c\,J(\pi_0)>\frac1{d-1}$. ∎

### Second preparation: longer axes count for more

Write N(y) for the integrand of (1) without the factor d/2 (with s held fixed), and put

@@18.

Then $r_i=1$ and $w_i=1$. Since $0\le k_j\le1$, $N(y)\le(1+y)^{-3/2}$ and $|g_j|\le1$, we may differentiate in time under the integral. From $\frac d{dt}\log r_j=g_i-g_j$ we get

@@19.

The number $w_j$ is a weight that says how much the motion of the j-th axis counts for the i-th axis. The $\widetilde W_j$ of the preceding subsection is $(d/2)W_j$.

**Lemma 2.** If $r_j>1$, then $w_j\ge\frac{3r_j}{2+r_j}>1$; if $r_j<1$, then $w_j\le\frac{3r_j}{2+r_j}<1$. Moreover, $w_j$ is larger for longer axes:

@@20

*Proof.* (9) holds because $k_j$ increases with $r_j$. Put $r=r_j$ and compare with $N_0(y)=(1+y)^{-3/2}(1+r^2y)^{-1/2}$, the case of only two axes. The ratio

@@21

is non-increasing in y. On the other hand $k_j/k_i=r^2(1+y)/(1+r^2y)$ decreases in y if r > 1 and increases if r < 1. Now $w_j$ is the mean of $k_j/k_i$ with weight $N\,k_i$. To replace the weight $N_0\,k_i$ by $N\,k_i$ is to multiply it by a non-increasing function, so the mean of a decreasing function does not go down, and the mean of an increasing function does not go up. Hence $w_j$ is at least the value for two axes if r > 1, and at most that value if r < 1.

The case of two axes can be computed. Since $\int N_0\,dy=\frac2{1+r}$, we have $\int N_0k_j\,dy=-r\,\frac{\partial}{\partial r}\int N_0\,dy=\frac{2r}{(1+r)^2}$. Integrating $(y\,N_0)'$ gives $3\int N_0k_i\,dy+\int N_0k_j\,dy=2\int N_0\,dy$, so $\int N_0k_i\,dy=\frac{2(2+r)}{3(1+r)^2}$. The ratio is $\frac{3r}{2+r}$. ∎

### Proof of Proposition 1

Let $S_i\le0$. We split the right-hand side of (8) in two, according to $g_j=\pi_j-\bar\pi_j$:

@@22

The first sum on the right is called the **gain** and Λ the **loss**; Λ is defined in (11).

**The gain.** By Lemma 2, $w_j-1$ and $\pi_j-\pi_i$ have the same sign (both are 0 if $r_j=1$), so $w_j(\pi_j-\pi_i)\ge\pi_j-\pi_i$. Summing over j and using $\sum\pi_j=1$,

@@23

**The loss.** On the side of the reciprocals, $-w_j(\bar\pi_j-\bar\pi_i)$ is negative only for short axes ($r_j<1$). Comparing the integrands in (6) for $\bar\pi$ gives $\bar\pi_i\ge r_j^2\,\bar\pi_j$, so the total loss Λ satisfies

@@24.

It is enough to show that the gain exceeds the loss.

*d ≥ 4.* For 0 ≤ r ≤ 1 we have $\frac{3r(1-r^2)}{2+r}<\frac{11}{24}$. This is the same as $72r^3-61r+22>0$, and the minimum of the left-hand side is $22-\frac{122}3\sqrt{\frac{61}{216}}>0$ (compare the squares: $\frac{122^2\cdot61}{9\cdot216}<468<22^2$). Since $\sum\bar\pi_j=1$, we get $\Lambda\le\frac{11}{24}$. By Lemma 1 and (10) the gain is greater than $1-\frac{13}{24}=\frac{11}{24}$.

*d = 3.* Since $S_i\le0$, the i-th axis is not the longest. If there is no shorter axis, then Λ = 0 and the gain is positive. If there is one, there are exactly one shorter axis j and one longer axis m. From $\bar\pi_j+\bar\pi_i\le1$ and $\bar\pi_i\ge r_j^2\bar\pi_j$ we get $\bar\pi_j\le\frac1{1+r_j^2}$, so

@@25.

The last inequality is the same as $9r^3+2r^2-7r+2>0$. By $r(3r-\frac43)^2\ge0$ the left-hand side is at least $10r^2-\frac{79}9r+2$, which is positive because its discriminant is negative.

For the gain we need a better estimate than (10). Comparing the integrands in (6) gives $\pi_m\le r_m^2\pi_i$. With $\pi_j\le\pi_i$ and Lemma 1 ($\pi_i<\frac7{30}$),

@@26,

so $r_m>\frac32$ and, by Lemma 2, $w_m>\frac97$. Since $\pi_j-\pi_i\le0$ and $w_j\le1<\frac97$, we have $w_j(\pi_j-\pi_i)\ge\frac97(\pi_j-\pi_i)$. Hence

@@27. ∎

### Proof of Theorem 2

Part 1. If $C_i=0$, then $S_i<0$, and Proposition 1 with s = 0 gives $\dot C_i>0$. If $S_i=0$, then s = 1 gives $\dot S_i>0$. A function that is increasing wherever it is 0 can be 0 at most once: between two zeros there would have to be a place where it passes through 0 downwards.

As one goes back into the past, $l_d/l_i$ grows without bound by part 3 of Theorem 1, so $A_i(0)$ and $A_i(1)$ tend to 0. Hence both $C_i$ and $S_i$ are negative sufficiently far in the past. In the future the shape tends to the ball, so $C_i\to1-\frac1d>0$ and $S_i\to\frac{d-2}{2(d-1)}>0$. So each of them is 0 exactly once. Since $S_i<C_i$, $C_i$ comes first.

Part 2 holds because there is a pair exactly when $C_i>0>S_i$.

Part 3. While the pair exists, $s_i$ is the root of $A_i(s)-B(s)=0$. For 0 < s < 1 we have $\partial_sA_i\le0<B'$, so by the implicit function theorem

@@28.

The numerator is positive by Proposition 1, because $S_i<0$. That the limits at the two end times are 0 and 1 follows from the continuity of $A_i-B$ and the uniqueness of the root. ∎

### What is not claimed

The condition $S_i\le0$ cannot be removed from Proposition 1. After the pair has left, $C_i$ may decrease. Let d ≥ 3, fix a direction ω ∈ H whose components are in the order of the lengths and which has $\omega_{d-1}>0$, and let a = εω (ε > 0). By the expansion $A_i(0)=1+\frac{2d}{d+2}a_i+O(|a|^2)$ at the ball and the proof of Theorem 1,

@@29,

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

@@30.

Hold h fixed and put $P(b)=\Phi(-h-\frac b2,\,b,\,h-\frac b2)$. The shape with the sign of b reversed is obtained by reversing all signs of a and exchanging the first and third components. Neither changes Φ, so P is an even function. By the Hessian matrix in the proof of Theorem 1, the second derivative of Φ in a direction x is twice the mean of the variance of the components of x with the weights p, plus a term of the same form from the side of the reciprocals. The variance is 0 only when all components of x are equal, so on H the second derivative is positive in every direction, and $P''>0$. Hence $P'(b)$ has the same sign as b. By (5),

@@31,

so $\dot b=\dot a_2=-g_2$ has the sign opposite to b, and is 0 if b = 0. We held h fixed only while differentiating; this relation of signs holds for every shape. A shape with b = 0 moves with b = 0. Since solutions are unique, no other path can reach b = 0 in finite time. So the sign of b does not change.

If b ≤ 0, then $\dot a_2\ge0$, and $\dot s_2>0$ while the pair exists, so X strictly increases.

Let b > 0. We look at $\dot s_2$ just before the exit. In three dimensions $\xi_1$ is uniformly distributed on [−1, 1], so as s → 1

@@32

(the integrand increases with s, so monotone convergence applies). On the other hand, by (8) and $0\le k_j\le1$, $N(y)\le(1+y)^{-3/2}$, $|g_j-g_2|\le2$, the absolute value of $\partial_tA_2(s)$ is at most $\frac32\cdot2\cdot(2\cdot2)=12$ for every shape, and $\partial_sA_2\le0$. So $0<\dot s_2\le\partial_tA_2(s_2)/B'(s_2)\to0$. Hence, as t tends to T from below,

@@33. ∎

In terms of lengths: the distance decreases at the end when the middle axis is longer than the geometric mean of the shortest and the longest. The reason is that the ellipsoid itself is shrinking in that direction. The remaining fraction of the way to the surface goes on decreasing all the while. The example of Figure 2 has $1.4^2<1\cdot60$ and belongs to the case in which the distance, too, keeps increasing. When $l_2^2$ is only slightly larger than $l_1l_3$, the middle axis shrinks slowly. Numerically, the distance then begins to decrease only very close to the surface.

That $B'$ grows without bound, which was used in the proof, is special to three dimensions; in four and more dimensions $B'(1)$ is finite. Whether the same thing happens in four or more dimensions is not discussed here.

## 5 How many ways back are there?

In this section, too, let d ≥ 3 and let all semi-axes have different lengths. Put n = d − 1 and leave out the longest axis and renumber the remaining n axes **in decreasing order of length** as j = 1, …, n. This j-th axis is the (d − j)-th in the original numbering. Let $b_j$ be the time at which its pair is born and $e_j$ the time at which it leaves.

For any given shape, both C and S are larger for longer axes. Each of them passes from negative to positive only once, so the longer axes change first:

@@34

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

@@35.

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
