---
title: "Squeeze It, and They Come In from Outside"
subtitle: "A Pair of Stationary Points of an Ellipsoid Comes from Infinity, Passes through the Surface, and Vanishes at the Centre"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "Version 1.0 · 30 December 2026 · doi:10.5281/zenodo.25772763"
---

## What this paper shows

Flatten a ball little by little, from above and below. At a certain moment two points appear infinitely far away and approach along the direction of flattening. They pass through the surface, go inside, and, when the ball is flattened still further, meet at the centre and vanish.

![](oi_en_fig1_life.pdf){width=92%}

**Figure 1.** What happens when a ball is flattened. Above: sections, drawn at equal volume. Below: the distance of the two points from the centre (both are at the same distance). The five dots on the curve correspond, from left to right, to the five sections above. The vertical scale is compressed so that infinity fits in, and is not uniform. The numbers are the ratio "long radius ÷ short radius": the points appear at infinity at about 1.155, pass through the surface at 1.678, and reach the centre and vanish at 2.947. The curve comes from floating-point computation and is not used in the proofs.

Look around at the surface of the ellipsoid from a point and average how obliquely the lines of sight meet it: this gives the point a value. The value splits into two forces, one that pulls towards the centre and one that pushes outwards. The points that appear are places where these two balance exactly. At the centre, too, both forces are 0, but here we follow the balance points other than the centre. They appear two at a time, so we call them a "pair". To measure from outside we adopt two conventions, under which the total volume comes out right (Section 2). With this way of measuring, we prove the following for ellipsoids in three dimensions.

1. **They come from outside.** When a ball is flattened, the pair approaches from infinity along the short axis and goes inside. A pair never comes along the longest axis.
2. **There is only one pair.** An axis carries at most one pair. As long as the pair exists, its position moves without a break when the shape changes continuously. So the pair that was outside and the pair that has gone inside are the same pair. If the three axes all have different lengths, there is no balance point anywhere in space except on the axes.
3. **It stops at the boundary.** When the shape changes smoothly, the speed of the pair is 0 at the moment when it passes through the surface (its position being measured as a fraction of the current length of the semi-axis).

The earlier papers looked only at the inside of the ellipsoid. There the pair seemed to appear suddenly at the surface. Seen together with the outside, the surface is not where the pair is born; it is a place that the pair passes.

## Abstract

For an ellipsoid and a point (the base point), look around at the surface from the base point, let θ be the angle between the line of sight and the normal, and consider the average of −log cos θ with the volumes of the cones as weights. The earlier papers [1], [2] and [4] studied the stationary points of this quantity for base points inside the ellipsoid. In this paper the base point goes outside.

From outside, part of the surface is seen from behind. We adopt two conventions. The volumes of the cones always add up to the volume of the ellipsoid, wherever the base point is. An angle seen from behind is read in the same way as an angle seen from the front. Suppose that the quantity is the average of a product of a continuous weight, determined by the cone's share alone, and a function of the angle alone. Then these two conventions determine the quantity outside uniquely (Theorem 1).

The quantity splits into the potential of a force by which the whole interior pulls the base point and the potential of a force by which an entropy pushes it. On the axes of an ellipsoid in three dimensions, both forces can be written as integrals of one form that is the same whether the base point is inside, on the surface or outside. For ellipsoids in three dimensions we prove the following. If the three semi-axes all have different lengths, the stationary points in the whole space lie only on the axes, and their number is 1, 3 or 5 (Theorem 2). Apart from the centre, an axis carries at most one pair of stationary points. It carries one if and only if the sum of the squares of the other two semi-axes is greater than 8/3 times the square of the semi-axis on that axis and the centre is a valley along that axis (κ > 0 in Theorem 3). As long as the pair exists, its position has no break when the shape changes continuously, even as it crosses the surface. As the sum approaches 8/3 times the square, the pair goes off to infinity; when the centre ceases to be a valley, the pair arrives at the centre (Theorem 3). When the shape changes smoothly, the rate of change of the position of the pair, measured as a fraction of the current length of the semi-axis, is 0 at the moment when the pair passes through the surface (Theorem 4). For a flattened ball the pair appears from infinity when the ratio of the long radius to the short radius exceeds $2/\sqrt3$; for a stretched ball the pair is on the surface when the ratio is exactly $1+\sqrt2$.

In the plane, the pair of a non-circular ellipse never goes outside (Section 8). In four and more dimensions, too, pairs come in from infinity, with another threshold, but the proof is not given in this paper (for nine and more dimensions the proof has not yet been checked independently). No numerical computation is used in the proofs of Theorems 1–4.

## 1 Introduction

**The question.** Do stationary points belong only to the inside?

Look around at the surface from a point inside. A line of sight may meet the surface at a right angle or obliquely. Let the average obliqueness be the value of that point. If the value is regarded as a height, a landscape forms inside the ellipsoid. A point where the slope of the first step is 0 in every direction is called a stationary point. Valley floors, passes and mountain tops are examples.

The earlier papers counted these stationary points inside the ellipsoid. When the three semi-axes all have different lengths, there may be, besides the centre, pairs of stationary points on the axes: at most one pair on each axis, its two points lying on either side of the centre [1], [2]. As the shape changes, a pair appears suddenly just inside the surface, moves inwards, and vanishes at the centre. If the shape changes the other way, the pair is born at the centre, leaves through the surface and is gone [4].

Where, then, did the pair go when it left through the surface? To answer this, we must be able to measure the same value outside.

**The answer.** Two conventions determine the way of measuring uniquely (Section 2). Measured in this way, the pair did not vanish at the surface. It goes outside and moves farther away. When a flattened ball is returned to a ball, the pair goes off to infinity before the ball is reached. Reverse the direction, and we have Figure 1: squeeze it, and they come in from outside.

**Words.** We call the surface of the ellipsoid the boundary, the space within it the **inside**, and the space beyond it the **outside**. The points of the boundary belong to neither. "Off the axes" means not on any axis; such points exist inside, on the boundary and outside. The "Outside" in the title of the earlier paper [3], *One, Three, Five, and Nothing Outside*, meant outside a certain disc that lies inside the ellipsoid. It did not mean the outside of the ellipsoid.

"Moves", "speed" and "stops" describe how the position of the pair changes when the shape is changed. They do not refer to physical time. "The pulling force" and "the pushing force" are likewise names taken from the form of the formulas, and are not the gravity of nature (Section 3).

**Plan.** Section 2 fixes the way of measuring outside. Section 3 splits the quantity into two forces. Section 4 writes the pulling force as a single integral and shows that nothing balances off the axes. Section 5 is the core: it writes the pushing force in the same form, and shows that an axis carries at most one pair and which path the pair follows. Section 6 is about stopping at the boundary, Section 7 about the way back to the ball, and Section 8 about other dimensions.

## 2 How to measure outside

**The quantity inside.** Let the dimension be d ≥ 2; unless stated otherwise, d = 3. Let the semi-axes be $l_1,\dots,l_d>0$, let L = diag($l_1,\dots,l_d$), and write Lξ (|ξ| = 1) for a point of the surface and Lq for the base point. Then |q| < 1 is the inside, |q| = 1 the boundary (the surface) and |q| > 1 the outside. We write ⟨·⟩ for the uniform average over the unit sphere, and put

$$
k=1-q\cdot\xi,\qquad \cos\theta=\frac{k}{|L(\xi-q)|\,|L^{-1}\xi|}.
\tag{1}
$$

Here θ is the angle between the direction from the base point to the point of the surface and the outward normal there. The number k is the density (with respect to the uniform measure on the unit sphere) of the share of volume of the cone with its apex at the base point and a small piece of the surface as its base. Since L does not change ratios of volumes, it suffices to consider the unit ball, where 1 − q·ξ is the distance from the apex q to the tangent plane at ξ. For a base point inside, both k and cos θ are positive, and the quantity is F(q) = ⟨k (−log cos θ)⟩.

**What happens outside.** When the base point goes outside, part of the surface is seen from behind. There both k and cos θ are negative. We must decide how to count k and how to read a negative cos θ.

**Convention 1: the total volume is always the same.** We add the volumes of the cones with signs. A cone on a piece of surface seen from behind is subtracted. Then what was counted in excess cancels exactly, and the total is always the volume of the ellipsoid. If the way of counting k is expressed by a weight w(k), not yet determined, the convention says that ⟨w(k)⟩ = 1 for every base point.

**Convention 2: an angle seen from behind is read in the same way as an angle seen from the front.** The tilt that a line of sight makes with a surface is the same from either side. So we ignore the sign of cos θ and use only its size.

**Theorem 1.** Let the dimension be d ≥ 2. Let ψ be a function on the non-zero real numbers. Suppose that, wherever the base point is, the quantity has the form $\langle w(k)\,\psi(\cos\theta)\rangle$, where w is continuous, w(k) = k for k > 0, and ψ(c) = −log c for c > 0. If ⟨w(k)⟩ = 1 for all q and ψ(−c) = ψ(c), then w(k) = k and ψ(c) = −log |c|.

The quantity, with the outside included, is therefore

$$
F(q)=\langle k\,(-\log|\cos\theta|)\rangle.
\tag{2}
$$

For directions with k = 0 (including ξ = q when the base point is on the surface), the whole product is read as 0. Such directions have measure 0 on the sphere.

*Proof.* The function ψ is determined at once by Convention 2. Put e(u) = w(u) − u. Then e = 0 for u ≥ 0, and ⟨e(k)⟩ = 0 because ⟨k⟩ = 1. Let r = |q| > 1. The density of the component x = ξ·q/r in one direction is proportional to $(1-x^2)^{(d-3)/2}$, and e(1 − rx) can be non-zero only for x > 1/r. Put $v=r^2x^2$, $\rho=r^2$ and $G(v)=e(1-\sqrt v)/(2\sqrt v)$. Then for all ρ > 1

$$
\int_1^\rho G(v)\,(\rho-v)^{\frac{d-3}2}\,dv=0.
$$

The left-hand side is a constant multiple of the integral of G of order (d − 1)/2 (fractional orders included). Take an integer m > (d − 1)/2, multiply by $(T-\rho)^{m-\frac{d-1}2-1}$ and integrate over ρ from 1 to T; this gives $\int_1^T(T-v)^{m-1}G(v)\,dv=0$ (G is bounded, so the order of integration may be exchanged, and the inner integral is $(T-v)^{m-1}$ times a positive constant, a value of the beta function). Differentiating m times in T gives G(T) = 0. Hence e = 0. ∎

The two conventions did not come out of a calculation. They were chosen. Convention 1 keeps, outside, the balance of volumes that holds inside. Convention 2 leads to the same conclusion as keeping the rule "the logarithm of a product is the sum of the logarithms" for negative numbers as well (ψ(ab) = ψ(a) + ψ(b)). Merely requiring the value and the slope to join at the surface does not determine the quantity. For example, if a constant is added to ψ on the back side only, both the value and the slope still join.

**With other conventions the story changes.** Keep the function of the angle and change only the weight. If the cones on the back are added (weight |k|), another pair appears outside, meets at the surface the pair that comes from inside, and both vanish. If only the part of the surface where k is positive is counted, the pair does go outside at first, but at about 1.09 times the distance to the surface it meets another pair and vanishes. This was observed numerically on the middle axis along the way back to the ball [4] from the shape whose semi-axes are in the ratio 1 : 1.4 : 60. The theorems of this paper, by which the pair continues to infinity, concern the way of measuring that keeps the balance of volumes.

## 3 The pulling force and the pushing force

We split the logarithm in (1). The average $\langle(q\cdot\xi)\log|L^{-1}\xi|\rangle$ changes its sign when ξ is replaced by −ξ, so it is 0. Hence

$$
F(q)=D(q)-E(q)+\text{constant},\qquad D(q)=\langle k\log|L(\xi-q)|\rangle,\qquad E(q)=\langle k\log|k|\rangle.
\tag{3}
$$

By a force we mean here the reverse of the slope of the height F, that is, −∇F = −∇D + ∇E. The balance points are the same whether we measure in the coordinate q or in the actual position Lq.

**The distance part D gives a force by which the whole interior pulls.** Write $\mathbb E_B$ for the average as u runs uniformly over the interior of the unit ball. Applying the divergence theorem to (u − q) log |L(u − q)|, we obtain

$$
D(q)=\mathbb E_B\log|L(u-q)|+\frac1d.
\tag{4}
$$

Here q may be inside, on the surface or outside (one removes a small ball around u = q and uses the fact that its contribution tends to 0). The signed average over the surface has turned into an average over the whole interior. Thus D is the logarithmic potential of a mass that fills the ellipsoid uniformly. This formula corresponds to the one in Section 2.7 of O'Hara [5], with signs and volumes adapted to ours.

In terms of the actual position, D gives the force by which every point of the interior pulls the base point with a strength inversely proportional to the distance. The gravity of nature, in three dimensions, is inversely proportional to the square of the distance, so this is a different force. In a world that is only a plane, it would have the same form as the gravity of a uniform ellipse.

**The entropy part E gives a force that pushes.** Since k is a share whose average is 1, ⟨k log |k|⟩ is a quantity resembling an entropy (with negative shares included). It depends on |q| only and does not know the shape of the ellipsoid. Let t be one component of the point on the sphere. Then for r = |q| > 0

$$
E'(r)=-\langle t\log|1-rt|\rangle=\Bigl\langle\frac t2\log\frac{|1+rt|}{|1-rt|}\Bigr\rangle>0,
\tag{5}
$$

so E increases with the distance from the centre. It enters F with a minus sign, and therefore, in the coordinate q, pushes the base point straight outwards from the centre.

The stationary points are the places where the two forces balance. At the centre both forces are 0.

![](oi_en_fig2_forces.pdf){width=100%}

**Figure 2.** The two forces on the short axis of a flattened ball. The horizontal axis is the position, with the surface at 1, and the forces are measured in the same coordinate. At the centre both are 0. The black dot marks the balance point other than the centre. When the ball is flattened only slightly, the pull wins everywhere except at the centre. When it is flattened a little more, a balance point appears outside. When it is flattened further, the balance point is inside. The push (broken line) is the same in all three panels. The numbers are long radius ÷ short radius. The figure comes from floating-point computation.

In the middle and right panels of Figure 2, the pull wins on the side of the balance point nearer to the centre and the push wins on the far side. The pair is therefore a watershed: the combined force points towards the centre on the near side of the pair and away from the centre on the far side.

With the distance part alone, nothing balances on the boundary or outside. There is a plane through such a point that has the interior of the ellipsoid on one side, so the pull is not 0. A fact of the same kind for point masses is found in Motzkin and Walsh [6]. The pair outside appears only because there is a tug-of-war between two forces.

## 4 One formula, and the space off the axes

We write the pulling force as a single integral. The pushing force will be put into the same form in Section 5. Proposition 1 and Theorem 2 (a) of this section hold in every dimension d ≥ 2. The formula for the inside, and the fact that the stationary points inside are confined to the axes, are in [1]. Here we prove them with the boundary and the outside included.

**Proposition 1.** Let d ≥ 2 and put $\sigma(y)=\sum_jq_j^2\,\dfrac{l_j^2y}{1+l_j^2y}$. For all q

$$
\frac{\partial D}{\partial q_i}=\frac d2\,q_i\int_0^\infty\frac{l_i^2}{1+l_i^2y}\,\bigl(1-\sigma(y)\bigr)_+^{\frac d2-1}\prod_{j=1}^d(1+l_j^2y)^{-\frac12}\,dy.
\tag{6}
$$

Here $(\cdot)_+$ means that negative values are replaced by 0 (for d = 2, integrate only over the range where 1 − σ > 0).

*Proof.* Let $Q=|L(u-q)|^2$. The derivative of the logarithm is bounded by a multiple of the reciprocal of the distance from the singular point, and is locally integrable for d ≥ 2. If we integrate by parts with a small ball around the singular point removed, the boundary term tends to 0; hence $\partial D/\partial q_i=l_i^2\,\mathbb E_B[(q_i-u_i)/Q]$. This is the average over the ball of a locally integrable function, so it is continuous in q.

We compute the Laplace transform of $M(v)=\int_{|u|^2<v}\frac{q_i-u_i}Q\,du$ (v > 0). Writing $\frac1Q=\int_0^\infty e^{-tQ}dt$, we have a Gaussian integral in u. Completing the square, the j-th component gives $\exp\bigl(-\frac{\lambda t\,l_j^2q_j^2}{\lambda+t\,l_j^2}\bigr)$, and the mean of $q_i-u_i$ is $\frac{\lambda q_i}{\lambda+t\,l_i^2}$. With t = λy we obtain

$$
\int_0^\infty e^{-\lambda v}M(v)\,dv=\pi^{\frac d2}q_i\int_0^\infty\frac1{1+l_i^2y}\,\lambda^{-\frac d2}e^{-\lambda\sigma(y)}\prod_j(1+l_j^2y)^{-\frac12}\,dy.
$$

The integrals converge also with absolute values, so the order of integration may be exchanged. The function $\lambda^{-d/2}e^{-\lambda\sigma}$ is the transform of $(v-\sigma)_+^{d/2-1}/\Gamma(\frac d2)$. The original functions of both sides are continuous for v > 0 (for d = 2 as well: if q ≠ 0, σ is strictly increasing, so σ = v for at most one y) and grow at most polynomially, so they coincide. Put v = 1, multiply by $l_i^2$ and divide by the volume $\pi^{d/2}/\Gamma(\frac d2+1)$ of the unit ball; the result is (6). ∎

**Theorem 2.** Suppose that the semi-axes all have different lengths.

(a) Let d ≥ 2. The stationary points of F in the whole space lie only on the axes.

(b) Let d = 3. The number of stationary points, with the boundary and the outside included, is 1, 3 or 5.

*Proof.* (a) As seen in the proof of Proposition 1, D is continuously differentiable. So is E: the density of t is proportional to $(1-t^2)^{(d-3)/2}$ and so belongs to $L^{3/2}[-1,1]$, while log |1 − rt| = log r + log |t − 1/r| varies continuously in $L^3[-1,1]$ with r > 0. Hence (5) holds, E′ is continuous also at r = 1, and it tends to 0 as r → 0. Since E depends only on r = |q|, we have ∇E = E′(r) q/r for r > 0. If $q_i\ne0$ at a stationary point, then by (6)

$$
\frac d2\int_0^\infty\frac{l_i^2}{1+l_i^2y}\,\bigl(1-\sigma(y)\bigr)_+^{\frac d2-1}\prod_j(1+l_j^2y)^{-\frac12}\,dy=\frac{E'(r)}r.
$$

The right-hand side does not depend on i. On the left, only the factor $\frac{l_i^2}{1+l_i^2y}$ depends on i. For a fixed shape and fixed q, compare two axes: this factor is larger for the longer one. The remaining factors are non-negative, and positive near y = 0, so the integral is larger as well. Hence the components on two axes of different lengths cannot both be non-zero.

(b) By symmetry the centre is always a stationary point. By Theorem 3 below there is no pair on the longest axis, and at most one pair on each of the other two (a pair on the surface is also counted as one pair). The proof of Theorem 3 does not use (b). ∎

All three numbers do occur. Semi-axes in the ratio 1 : 1.01 : 1.02 give 1 point, 1 : 1.1 : 1.35 give 3 points and 1 : 1.1 : 1.5 give 5. It suffices to see, for each axis, whether the sum of the squares of the other two exceeds 8/3 times its square. For these shapes, which are close to a ball, every pair is outside. The reason, in the notation of the next section, is as follows. Let M be the largest of 1, a and b. In (7), h is at least 1/(1 + Mx), so κ ≥ 1/M − 1/3, and the centre is a valley if M < 3. For the three shapes M ≤ 9/4, and with u = x/(1 + x) in (7)

$$
D'(1)\ge\frac32\int_0^1\frac{1-u}{1+\frac54u}\,du\ge\frac9{17}>\frac12=E'(1)
$$

(the second inequality is Jensen's). At the surface the pull still wins, so every pair that exists is outside.

When some axes have equal lengths, any stationary points other than the centre in the plane or space spanned by those axes form circles or spheres. For a stretched ball the pair becomes a ring (Figure 3). For a flattened ball the two equal axes are the long ones, so the pair consists of just two points on the short axis.

## 5 At most one pair on an axis

From here on d = 3. On the i-th axis put q = s$e_i$ (s > 0). Thus s is the position, with the distance from the centre to the surface as 1. Let the other two axes be j and k, and put

$$
a=\frac{l_j^2}{l_i^2},\qquad b=\frac{l_k^2}{l_i^2},\qquad f(s)=F(s\,e_i),\qquad \kappa=\lim_{s\to0}\frac{f'(s)}s.
$$

The numbers a and b say how long the other two axes are compared with this one. If κ > 0, the centre is a valley along this axis.

**Theorem 3.**

(a) If a + b ≤ 8/3, then f′(s) > 0 for all s > 0. The axis carries no stationary point other than the centre. In particular, there is none on the longest axis.

(b) If a + b > 8/3, there is at most one s > 0 with f′(s) = 0. It exists if and only if κ > 0. Call it s\*; at s\* the function f has a strict local maximum along the axis.

(c) While the shape changes continuously with a + b > 8/3 and κ > 0, s\* moves continuously, without a break as it crosses the surface. If κ tends to 0 and the limit of a + b is greater than 8/3, then s\* tends to 0. If a + b tends to 8/3, then s\* grows without bound.

(d) Within the range a + b > 8/3 and κ > 0, if neither a nor b increases and at least one of them decreases, then s\* strictly increases.

Read in reverse, (d) says that the more this axis is shortened compared with the other two, the farther the pair comes in towards the centre. When one of a and b increases and the other decreases, the pair may move either way. For example, when (a, b) is changed from (2, 2) to (1.8, 2.05), s\* increases from 1.085 to 1.107; when it is changed to (1.95, 2.2), s\* decreases to 1.068 (floating-point computation).

There is no pair on the longest axis because there a ≤ 1 and b ≤ 1, so that a + b ≤ 2 < 8/3.

### Writing the two forces in the same form

Put S = s² − 1 and $K(x)=\sqrt{(1-xS)_+}$.

**The pull.** Enlarging the ellipsoid uniformly does not change F, so we may take $l_i=1$. With y = x in (6) we have σ = s²x/(1 + x), and hence

$$
D'(s)=\frac{3s}2\int_0^\infty\frac{K(x)}{(1+x)^2}\,h(x)\,dx,\qquad h(x)=\frac1{\sqrt{(1+ax)(1+bx)}}.
\tag{7}
$$

**The push.** One component t of a point on the sphere is uniform on [−1, 1], so $E(s)=\frac12\int_{-1}^1(1-st)\log|1-st|\,dt$ and

$$
E'(s)=\frac1{2s}+\frac S{4s^2}\,\Lambda,\qquad \Lambda=\log\frac{1+s}{|1-s|}
\tag{8}
$$

(for s = 1 the value is 1/2). This, too, can be written in the same form as (7):

$$
E'(s)=\frac{3s}2\int_0^\infty\frac{K(x)}{(1+x)^2}\,\eta(x)\,dx,\qquad \eta(x)=\frac{3-x}{3(1+x)}.
\tag{9}
$$

*Proof of (9).* Let S ≠ 0. Change the variable of integration from x to K. For S > 0, K runs from 1 to 0; for S < 0, from 1 to ∞. Since $\frac{dx}{(1+x)K}=-\frac{2\,dK}{s^2-K^2}$, in both cases $\int\frac{dx}{(1+x)K}=\frac{\Lambda}{s}$ (the integrals are over the range K > 0). Integrating by parts with K′ = −S/(2K), we obtain

$$
\int\frac{K\,dx}{(1+x)^2}=1-\frac{S\Lambda}{2s},\qquad \int\frac{K\,dx}{(1+x)^3}=\frac12-\frac S4\int\frac{dx}{(1+x)^2K}.
$$

Inserting K² = s² − S(1 + x) into the formula on the left, we also find $\int\frac{dx}{(1+x)^2K}=\frac1{s^2}\bigl(1+\frac{S\Lambda}{2s}\bigr)$. Since $\frac{\eta}{(1+x)^2}=\frac43(1+x)^{-3}-\frac13(1+x)^{-2}$, the right-hand side of (9) is

$$
2s\Bigl[\frac12-\frac S{4s^2}\Bigl(1+\frac{S\Lambda}{2s}\Bigr)\Bigr]-\frac s2\Bigl[1-\frac{S\Lambda}{2s}\Bigr]=\frac1{2s}+\frac{S\Lambda}{4s^2}
$$

(simplified with S = s² − 1). For S = 0 the formula holds because both sides are continuous in s. ∎

Therefore, putting g = h − η, we have inside, on the surface and outside alike

$$
f'(s)=\frac{3s}2\,P(S),\qquad P(S)=\int_0^\infty\frac{K(x)}{(1+x)^2}\,g(x)\,dx.
\tag{10}
$$

Here κ = (3/2)P(−1). The function P is continuous in S ≥ −1 and in a and b (as long as s stays bounded, the integrand is bounded by a constant multiple of $(1+x)^{-3/2}$).

### The sign changes only once

For x ≥ 3 we have η ≤ 0 < h, so g > 0. For 0 < x < 3 both h and η are positive, so the sign of g is the sign of 1/η² − 1/h², and

$$
\frac{9(1+x)^2}{(3-x)^2}-(1+ax)(1+bx)=\Bigl(\frac83-a-b\Bigr)x+\Bigl(\frac83-ab\Bigr)x^2+\sum_{n\ge3}r_nx^n,\qquad r_n>0.
\tag{11}
$$

All coefficients in the expansion of the square of $\frac{1+x}{1-x/3}=1+\frac43\bigl(x+\frac{x^2}3+\frac{x^3}9+\cdots\bigr)$ are positive.

- If a + b ≤ 8/3, then ab ≤ 16/9 < 8/3, so (11) is positive. Thus g > 0 for all x > 0.
- If a + b > 8/3, then (11) divided by x² is −c/x + (a constant) + (an increasing series) with c > 0, and is strictly increasing in x. It tends to −∞ as x → 0 and to +∞ as x → 3, so g changes from negative to positive exactly once, at some $x_0$.

### Proof of Theorem 3

(a) Since g > 0, (10) gives f′ > 0.

(b) For $S<1/x_0$ consider

$$
\frac{P(S)}{K(x_0)}=\int_0^\infty\sqrt{\frac{(1-xS)_+}{1-x_0S}}\;\frac{g(x)}{(1+x)^2}\,dx.
$$

As S increases, the expression under the root strictly increases for $x<x_0$, where g < 0. For $x>x_0$, where g > 0, it does not increase. Both effects lower the integral, so this ratio is strictly decreasing. For $S\ge1/x_0$ only places with g < 0 remain in the range K > 0, so P < 0. Hence P has at most one zero in S > −1, and if it has one, P changes there from positive to negative. The zero exists if and only if P(−1) > 0, that is, κ > 0. If P(−1) ≤ 0, then P(S) < 0 for all S > −1.

(c) Let $s_0$ be the value of s\* for some shape. For small ε > 0 we have f′($s_0-\varepsilon$) > 0 > f′($s_0+\varepsilon$). Since f′ is continuous also in the shape, the signs are the same for nearby shapes, and their only zero lies between these two points. Hence s\* is continuous. The case $s_0=1$ is included.

Suppose that κ tends to 0 and that the limit of a + b is greater than 8/3. If b grew without bound, h would tend to 0 and κ to −1/3; so a and b stay bounded as long as κ > 0. Therefore, from any sequence of shapes contradicting the claim we can take a convergent subsequence. For the limit shape P(−1) = 0, and since the ratio in (b) is strictly decreasing, f′(s) < 0 for all s > 0. So for every ε > 0 we have f′(ε) < 0 for nearby shapes, that is, s\* < ε. When a + b tends to 8/3, the limit shape satisfies f′(s) > 0 for all s > 0. So for any fixed $s_1$ > 0 we have f′($s_1$) > 0 for nearby shapes, that is, s\* > $s_1$. Even if the limit of a or b is 0, the integral (10) extends continuously, and the arguments in (a) and (b) go through unchanged.

(d) The function h is strictly decreasing in each of a and b. So when a or b decreases, f′ for the new shape is positive at the old s\*. The new shape also has a zero, and it is therefore greater than the old s\*. ∎

The pair is exactly on the surface when f′(1) = 0. The pair is inside when κ > 0 > f′(1), and outside when f′(1) > 0 and a + b > 8/3. (In the notation of [1] and [4], κ corresponds to $C_i$ and f′(1) to $S_i$.)

### Flattened and stretched balls

For shapes with two equal axes, the moments of arrival, passage and disappearance can be seen clearly.

| long radius ÷ short radius | flattened ball (a = b = R²) | stretched ball (a = 1, b = R²) |
|:--------------------|:------------------|:------------------|
| appears at infinity | $2/\sqrt3\approx 1.1547$ | $\sqrt{5/3}\approx 1.2910$ |
| passes through the surface | 1.6784 | $1+\sqrt2\approx 2.4142$ |
| vanishes at the centre | 2.9468 | 5.7760 |

The first row follows from a + b = 8/3. In the second row, for the stretched ball, (7) gives D′(1) = (2R + 1)/(R + 1)²; setting this equal to E′(1) = 1/2 gives R² − 2R − 1 = 0. The other numbers are numerical solutions of equations in R alone. As R increases, f′(s)/s strictly decreases for every s, so each of these R is unique. By (d), as R grows the pair moves in one direction only.

For a stretched ball, every sideways direction, in which it has become thin, is a short axis. The pair therefore becomes a ring and comes in from all sides at once (Figure 3).

![](oi_en_fig4_ring.pdf){width=92%}

**Figure 3.** A stretched ball seen along its long axis. The grey disc is the ellipsoid, the thick ring is where the forces balance, and the black dot is the centre. All are drawn with the short radius equal to 1. The third picture is exactly at the ratio $1+\sqrt2$. The figure comes from floating-point computation.

## 6 It stops at the boundary

The pair passes through the surface without a break. But this does not mean that nothing happens there.

**Theorem 4.** Let d = 3. Change the shape smoothly (so that it is continuously differentiable in t), and suppose that s\* = 1 at t = $t_0$. Then s\* is differentiable at $t_0$, and its derivative there is 0.

*Proof.* Put s = 1 + δ. By (8), as δ → 0,

$$
E'(1+\delta)-E'(1)=\frac\delta2\log\frac2{|\delta|}+O(|\delta|).
\tag{12}
$$

On the other hand, in (7) we have K = 1 for s = 1, and |K − 1| ≤ |s² − 1| x. For shapes near $t_0$, a and b are bounded below by a positive number, so $\int_0^\infty\frac{x\,h(x)}{(1+x)^2}dx$ is uniformly bounded. Hence D′(1 + δ) − D′(1) = O(|δ|), uniformly in the shape. Writing f′(s; t) for the shape at t, we therefore have

$$
f'(1+\delta;t)=f'(1;t)-\frac\delta2\log\frac2{|\delta|}+O(|\delta|).
$$

By (7), f′(1; t) is differentiable in t, and it is 0 at t = $t_0$, so it is O(|t − $t_0$|). At those t where δ = 0 there is nothing to prove. For s\* = 1 + δ with δ ≠ 0 the left-hand side is 0, so $\frac{|\delta|}2\log\frac2{|\delta|}\,(1+o(1))=O(|t-t_0|)$. By Theorem 3, δ → 0; hence |δ|/|t − $t_0$| → 0. ∎

![](oi_en_fig3_speed.pdf){width=78%}

**Figure 4.** The speed of the pair on the short axis of a flattened ball. The speed is the size of the change of position divided by the change of the logarithm of long radius ÷ short radius. The pair slows down as it approaches the surface, its speed is 0 at the surface, and it speeds up again after passing. The curve comes from floating-point computation; at the point on the surface the value given by Theorem 4 is plotted.

If the derivative of f′(1; t) at t = $t_0$ is not 0, then f′(1; t) changes sign and the pair crosses the surface. In that case, near $t_0$ the pair stops only at $t_0$, and its direction of motion does not change. The reason is that for s\* ≠ 1 we have f″(s\*) < 0, by the supplement below, and the derivative of s\* is $-\partial_tf'/f''$. When a ball is flattened and R, long radius ÷ short radius, is the variable, $\partial f'/\partial R$ is always negative, so the pair stops only once, when it passes through the surface.

*Supplement.* At a zero with S ≠ 0, the ratio in the proof of Theorem 3 (b) can be differentiated in S. The derivative of the square-root factor $K(x)/K(x_0)$ with respect to S is $\frac{x_0-x}{2K(x)K(x_0)^3}$ where K(x) > 0, and 0 beyond, where K(x) = 0. Its product with g is negative or 0, and negative for $0<x<x_0$. Hence P′(S) < 0 there, and f″ < 0. (For S > 0, the differentiation at the end of K can be justified by writing $\sqrt{m-x}=\int_x^m\frac{dv}{2\sqrt{v-x}}$ with m = 1/S and exchanging the order of integration.)

**Why does it stop?** Along the axis, the pair is at the top of a mountain. Formula (12) says that at the surface the curvature at the top becomes infinite. No corner forms. The slope remains continuous; only the bending becomes infinitely sharp. The more sharply a top is curved, the less it shifts when the shape is changed slightly. Away from the surface the speed of the pair is the size of $\partial_tf'/f''$, and the denominator f″ grows without bound as the surface is approached. It is the pushing force alone that causes this. The pulling force changes gently, even at the surface.

The position here is measured as a fraction of the current length of the semi-axis. The pair stops relative to the surface. If the surface itself is moving, the pair moves with it.

## 7 The way back to the ball

In [4], "the way back" was the name for the path along which the shape changes, at constant volume, in the direction in which the value at the centre falls fastest (the distance between shapes being measured by the logarithms of the semi-axes). Every ellipsoid returns to the ball along this path. When the three lengths are all different and the path is extended into both the past and the future, on every axis except the longest a pair is born at the centre exactly once and leaves through the surface exactly once.

The results of this paper tell us what happens to the pair after it has left.

**Corollary.** Let d = 3 and suppose that the semi-axes all have different lengths. Along the way back, extended into the past as well, the pair on the shortest axis, once born at the centre, always moves strictly outwards, passes through the surface, and goes off to infinity at a finite time. After that it never appears again.

*Proof.* By Theorem 1 of [4], along the way back the ratio of a longer axis to a shorter one is strictly decreasing throughout. For the shortest axis both a and b are squares of such ratios, so both decrease. Since h is decreasing in a and b, κ increases. So once κ > 0 holds, it continues to hold. If a + b ≤ 8/3, then κ > 0; so at the birth of the pair, where κ = 0, a + b is greater than 8/3. Since a + b strictly decreases and tends to 2, it then passes through 8/3 exactly once, at a finite time. Until then the pair moves outwards by Theorem 3 (d), and it goes off to infinity by (c). After that, (a) applies. ∎

On the middle axis, too, the pair always moves outwards as long as it is inside (Theorem 2 of [4]). After it has gone outside, the argument above cannot be used, because the ratio of the longest axis to this one decreases while the ratio of the shortest axis to this one increases. Along the path that starts from semi-axes in the ratio 1 : 1.4 : 60, the pair kept moving outwards after leaving (floating-point computation). We have not proved this in general.

## 8 Other dimensions

When a ball is flattened by shortening one axis only, the pair on that axis moves as follows. R is long radius ÷ short radius.

| dimension | path of the pair | at the surface (speed with respect to R) |
|:---------|:-----------------------------|:------------------------|
| 2 | never outside; inside for 1 < R < 3 | reached only in the limit of a circle |
| 3 | from infinity to the centre | 0 |
| 4 or more (\*) | from infinity to the centre | not 0 |

(\*) The proof for four and more dimensions is long and is not given here. Up to eight dimensions, the design role and the checking role proved it by different methods. For nine and more dimensions there is only the proof by the design role, which has not yet been checked independently (see "Data and code").

**The plane.** For a non-circular ellipse there is no stationary point on the boundary or outside. For a circle, F is constant on the boundary and on the whole of the outside. The two forces cancel exactly everywhere there.

*Proof.* Let d = 2 and consider either of the two axes. Let a be the square of the ratio of the length of the other axis to that of this one. For s ≥ 1 we have E′(s) = 1/s (put cos α = 1/s; the coefficient of cos φ in the Fourier expansion of log |cos φ − cos α| is −2 cos α, and (5) gives the result). By (6), $D'(s)=s\int_0^{1/(s^2-1)}(1+y)^{-3/2}(1+ay)^{-1/2}dy$ (for s = 1 the upper end is ∞). For a = 1 this equals 1/s. For a > 1 it is strictly smaller, and for a < 1 strictly larger. So if a ≠ 1, then f′(s) ≠ 0 for s ≥ 1. Combine this with Theorem 2 (a). ∎

The position of the pair inside is given in Theorem 4 of [4]. As the ellipse approaches a circle, s\* for the pair on the short axis tends to 1. So three is the first dimension in which a pair comes in from infinity.

**Four and more dimensions.** Parts (a) and (b) of Theorem 3 hold with 8/3 replaced by (d² − 1)/3 and a + b replaced by the sum of the squared ratios of the other semi-axes. For a ball this sum is d − 1, which is smaller than (d² − 1)/3. So shapes close to a ball have no pair. When a ball is flattened by shortening one axis only, a pair comes in from infinity, as in the table. For d ≥ 4, when the pair is on the surface, f″(1) is finite and negative (for shapes whose pair is not on the surface it can be positive). So the pair does not stop at the surface unless the rate of change of f′(1) is 0 at that moment.

## 9 Relation to earlier work

As far as the author knows, no earlier work extends this quantity to the outside of the ellipsoid and follows the pairs of stationary points. The range searched is limited, and this is not a claim that none exists. We list work that lies close.

**Volumes of cones with signs.** Counting the cones on the back with a minus sign is not new. Tang, Li and Leng [7] allow the origin to lie outside a polytope and state explicitly that the cone volumes then form a signed measure. Convention 1 is this way of counting.

**The distance part.** The right-hand side of (4) is a logarithmic potential, and the formula for it as an integral over the surface is in O'Hara [5]. That the balance points of the logarithmic potential of point masses do not lie outside a convex set containing the masses is stated in Motzkin and Walsh [6]. The formula of Proposition 1 for the inside, and the argument that the stationary points inside are confined to the axes, are in [1]. The single integral itself is much older. At the end of the nineteenth century Hobson [12] wrote the potentials of ellipsoids for inverse powers of the distance as single integrals, both inside and outside. If the power is p, differentiating his formula, dividing by −p and letting p tend to 0 gives (6) (on the boundary, by continuity; a comparison made by the design role and the checking role). For the logarithmic potential of an ellipse in the plane, explicit formulas inside and outside are known (Carrillo et al. [13]).

**Entropy with negative shares.** For the Wigner function W, which also takes negative values, Cerf, Hertz and Van Herstraeten [8] extended the entropy to complex numbers and used its real part −∫W log |W|. They also note that a real-valued extension is not unique. In this paper the extension is unique because we assume the form of a product of a weight and a function of the angle and adopt both conventions. Moreover, inside, in three dimensions, E is given by the same formula as the Wehrl entropy of a state of a qubit, up to sign and a constant (the formula is in Slater [9]). The position q of the base point corresponds to the vector that represents the state. We state only that the formulas agree and claim no physical meaning.

**Balance points of asteroids.** Around a rotating asteroid, the points where gravity and the centrifugal force balance move when the rate of rotation is changed. Fu and Soldini [10] reported that, when the rotation is slowed, four branches of balance points extend to infinity, and that when it is made faster they move inwards and may cross the surface. Jiang and Baoyin [11] classified how balance points meet and vanish inside the body, on its surface and outside it. The picture of one path joining infinity, the surface and the interior is found there. What differs is the quantity measured and the thing that is varied. For asteroids one measures gravity and the centrifugal force, and varies the rotation or the density. In this paper we measure a quantity of angles and vary the shape.

## 10 Scope and open problems

- **The way of measuring.** The quantity outside rests on the two conventions and on the form of a product of a weight and a function of the angle. If the conventions are changed, the story outside changes.
- **The measure of the angle.** We used −log |cos θ|. For θ², used in [3], we have not studied the outside.
- **Proof and computation.** The proofs of the theorems and the corollary do not rely on numerical computation. The figures, the decimals in the table, the examples with other weights and the example on the middle axis come from floating-point computation. The proof of the statements about four and more dimensions in Section 8 is not included.
- **The middle axis.** We do not know whether, along the way back, the pair on the middle axis always keeps moving outwards after it has gone outside.
- **The boundary.** The infinitely sharp bending at the surface may not be special to ellipsoids. What trace remains at the boundary of what shape? We leave this as the next problem.

## Process and AI disclosure

This research was carried out by one author and several AI systems with separate roles. The author posed the question, chose the title, chose the two conventions and decided which results to adopt; the author is responsible for the content. The view that "when it is squeezed, they come in from outside" and the question "does nothing change at the boundary?" came from the author on looking at the figures. The latter led to Theorem 4. The author calls this way of working the AI-I-AI Verification Cycle.

- **Design** (ChatGPT Codex, OpenAI; the model, by the author's setting, was GPT-6.3 Astra): independent proofs of Theorems 1, 2 (a), 3 and 4 and Proposition 1 (for the function of the angle in Theorem 1, from another condition with the same conclusion); a check of Theorem 2 (b); the method of the Laplace transform in the proof of Proposition 1; for four and more dimensions, the proof of the number of pairs and the condition for their existence, and of the path and speed in the table of Section 8; the comparison with Hobson [12].
- **Checking** (Claude Code, Claude Opus 5.6, Anthropic): independent proofs of Theorems 1–4 and Proposition 1 (for Proposition 1, a different proof by the Fourier transform); the proof of (9) that does not use series; the proof of the corollary in Section 7; the proof for the plane; a different proof for dimensions up to eight.
- **Audit** (Claude, Claude Opus 5.6, Anthropic): the first proofs of Theorems 1 and 3, and the first proofs of Theorems 2 and 4; figures; checking of the literature; request texts; drafting of this manuscript.
- **Literature** (Perplexity; ChatGPT, OpenAI): search for earlier work.
- **Outside reader** (Gemini, Google): read version 0.5 of the Japanese draft throughout. It reported that it noticed no mathematical error in the parts it checked; it did not check the details of the proofs of Proposition 1 and (9), the inequality for the examples in Section 4, the corollary in Section 7, Section 8, the numerical values or Figure 3. It pointed out passages that were hard to follow, and explanations were added.

For each task, the design role and the checking role first recorded their own proofs without opening each other's answers or the audit role's proof for that task, and only then read the audit role's proof or draft and compared (according to their own statements). Both had derived the value 8/3 themselves, from an expansion far away, during the task on Theorem 1, where the request did not disclose the value. In the task on Theorem 3 they knew the value. The proofs arrived at the same single integral by different routes. The checking role and the audit role are AIs of the same kind, so they may make the same kind of mistake.

The audit role's proof contained an error. It had taken the second derivative to be finite and negative at the surface as well, whereas in fact the difference quotient of f′ diverges to negative infinity. The design role and the checking role each found this. The audit role also stated wrongly that the pair in the plane, too, goes off to infinity; the answers of the two roles showed that this was wrong. Version 0.2 of the draft also contained overstatements and places where reasons were lacking, and it was corrected after reviews by the two roles. Their checks found shortcomings in version 0.4 as well. The statement that f″(1) is negative in four and more dimensions lacked the condition "when the pair is on the surface", and the design role gave a counterexample. The way in which (6) is obtained from Hobson's formula was also described wrongly. Both were corrected.

All these are internal checks, and we do not count them as external refereeing. The paper has not been externally refereed. AI systems are not authors. This English version was translated from the approved Japanese text by the audit role. The design role and the checking role each compared version 0.4 of it with the Japanese text.

The bibliographic data of [5]–[13] were checked against a registry. The audit role read the contents of [5]–[8], [10] and [11] through automatic summaries of the texts, and those of [9] through search excerpts. The passages cited were read in the texts themselves by the design role for [5], [6], [7], [9], [12] and [13], and by the checking role for [5], [7], [8] and [13] (for [7], [8] and [13], in the arXiv versions). A corrigendum to [5] has been published. We have not seen its text, but the formula cited appears in the arXiv version that is later than the corrigendum, and in this paper it is also derived directly as (4).

## Data and code

Repository: <https://github.com/cotaxxxx/bg-triaxial-family>

| Item | commit |
|:-------------------------------|:---------------------------------------------|
| Theorem 1: answer of the design role | `76a4e07e8cd0d239026c72241c84c98e160a1bbe` |
| the same: comparison with the audit role's proof | `7178d9b5abc19f2ae1a183dada3ff1ec01ac893d` |
| Theorem 1: answer of the checking role | `b8ba4fb31d2ba8621a8f92d7a4f4642966390bba` |
| the same: comparison with the audit role's proof | `ce6b8589fa264763bd08150b1b7054c0a7875f31` |
| Theorem 3 and other dimensions: answer of the design role | `3e98bd0d89eebfa1a57fbf5bc9143689e3f3edf2` |
| the same: comparison with the audit role's proof | `926075ef780fc230e3dc8ef9182a8dc39b525ea9` |
| Theorem 3 and other dimensions: answer of the checking role | `f9c2fa0b4ab9523b79f9d251edac7a567c7e1ca5` |
| the same: comparison (proofs of (9) and of the corollary in Section 7) | `e0ba05d3389d7586bc9eee1dbe9ba2df315301ee` |
| Proposition 1, Theorem 2 (a) and Theorem 4: answer of the design role | `e538f760bbf5f21b023087377c98cc5f86498fa0` |
| review of draft v0.2 by the design role | `ec7d03b7152b6c2e984843b8a8e657480034ea86` |
| Proposition 1, Theorem 2 (a) and Theorem 4: answer of the checking role | `ea3a901b81c0c00f5197437a1606466014330485` |
| review of draft v0.2 by the checking role (proof for the plane) | `7dbb71e66063afe9ff8adc9797aabec9b00edc8f` |
| check of v0.4 in Japanese and English by the design role (counterexample for f″(1)) | `9c8558b27941e51a556331c1d797631615ba4b17` |
| check of v0.4 in Japanese and English by the checking role | `b3ac6eef83af74c032f81b07953d0bea22923d6b` |

No computer calculation is used in the proofs of the theorems and the corollary.

\begin{flushright}
Experimental Engineer\\
DAYBREAK project\\
Katsushi Furuta
\end{flushright}

## References

[1] K. Furuta, *Two More Points Each Time, Still One Island: Stationary Points of Ellipsoids in Every Dimension, and the Shapes with the Most of Them*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25767533

[2] K. Furuta, *The Ruler That Untangles: Measure the Angle by a Logarithm, and the Stationary Points of an Ellipsoid Can Be Counted by Hand*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25734612

[3] K. Furuta, *One, Three, Five, and Nothing Outside: Stationary Points of an Angle Energy on Triaxial Ellipsoids*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25695235

[4] K. Furuta, *The Way Back to the Ball: Once a Pair of Stationary Points of an Ellipsoid Vanishes, It Never Returns*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25768527

[5] J. O'Hara, Renormalization of potentials and generalized centers, *Adv. in Appl. Math.* 48 (2012), 365–392. doi:\allowbreak{}10.1016/j.aam.2011.09.003

[6] T. S. Motzkin, J. L. Walsh, Equilibrium of inverse-distance forces in three-dimensions, *Pacific J. Math.* 44 (1973), 241–250. doi:\allowbreak{}10.2140/pjm.1973.44.241

[7] Z. Tang, J. Li, G. Leng, SL(n) contravariant function-valued valuations on polytopes, *Adv. in Appl. Math.* 157 (2024), 102693. doi:\allowbreak{}10.1016/j.aam.2024.102693

[8] N. J. Cerf, A. Hertz, Z. Van Herstraeten, Complex-valued Wigner entropy of a quantum state, *Quantum Stud. Math. Found.* 11 (2024), 331–362. doi:\allowbreak{}10.1007/s40509-024-00325-8

[9] P. B. Slater, Quantum and Fisher information from the Husimi and related distributions, *J. Math. Phys.* 47 (2006), 022104. doi:\allowbreak{}10.1063/1.2168125

[10] X. Fu, S. Soldini, Equilibrium point evolution and the associated characteristic curves of an asteroid, *Mon. Not. R. Astron. Soc.* 538 (2025), 2245–2254. doi:\allowbreak{}10.1093/mnras/staf419

[11] Y. Jiang, H. Baoyin, Annihilation of relative equilibria in the gravitational field of irregular-shaped minor celestial bodies, *Planet. Space Sci.* 161 (2018), 107–136. doi:\allowbreak{}10.1016/j.pss.2018.06.017

[12] E. W. Hobson, On some general formulae for the potentials of ellipsoids, shells, and discs, *Proc. London Math. Soc.* s1-27 (1895), 519–544. doi:\allowbreak{}10.1112/plms/s1-27.1.519

[13] J. A. Carrillo, J. Mateu, M. G. Mora, L. Rondi, L. Scardia, J. Verdera, The ellipse law: Kirchhoff meets dislocations, *Comm. Math. Phys.* 373 (2020), 507–524. doi:\allowbreak{}10.1007/s00220-019-03368-w

\newpage

## Title and abstract in Japanese

\begingroup\jafont\XeTeXlinebreaklocale "ja"\XeTeXlinebreakskip=0pt plus 1pt

**潰すと、外から中に入ってくる**

**楕円体の停留点の対は、無限の遠くから来て、表面を通り、中心で消える**

楕円体と一つの点（基点）に対し、基点から表面を見回したときの、視線と法線の角 θ の −log cos θ を、錐の体積を重みに平均した量を考える。先の論文 [1]、[2]、[4] では、基点が境界内にある場合の停留点を調べた。本論文では、基点を境界外へ出す。

境界外では、面を裏から見る向きがある。二つの約束を置く。錐の体積の合計は、基点がどこにあっても、いつも楕円体の体積に等しい。裏から見た角も、表から見た角と同じに読む。量が、錐の割合だけで決まる連続な重みと、角だけの関数との、積の平均であるとすると、この二つから、境界外での量は一つに決まる（定理 1）。

この量は、中身の全体が基点を引き寄せる力のポテンシャルと、エントロピーが基点を押し出す力のポテンシャルに分かれる。三次元の楕円体の軸の上では、二つの力を、基点が境界内にあっても、表面にあっても、境界外にあっても変わらない、一つの形の積分に書ける。三次元の楕円体について、次を証明する。三本の半軸の長さがすべて違えば、空間の全体で、停留点は軸の上だけにあり、個数は 1、3、5 のどれかである（定理 2）。中心のほかの停留点は、一本の軸に多くても一対で、あるのは、ほかの二本の半軸の二乗の和が、その軸の二乗の 8/3 倍より大きく、しかも中心がその軸に沿って谷である（定理 3 の κ > 0）とき、そのときに限る。対がある間、形を連続に変えると、その位置は表面を越えるときも途切れない。和が 8/3 倍へ近づくと無限の遠くへ去り、中心が谷でなくなるとき中心へ着く（定理 3）。形をなめらかに変えるとき、対が表面を通る瞬間、その時の半軸の長さで割って測った位置の、形の変化に対する速さは 0 になる（定理 4）。潰した球では、長い半径と短い半径の比が $2/\sqrt3$ を超えると、対が無限の遠くから現れ、伸ばした球では、比がちょうど $1+\sqrt2$ のとき、対が表面にある。

平面では、円でない楕円の対は境界外へ出ない（第 8 節）。四次元以上でも、しきいを替えて、無限の遠くから入ってくるが、その証明は本論文には書かない（九次元以上の証明には、独立な確認がまだない）。定理 1〜4 の証明に、数値の計算は使っていない。

\endgroup
