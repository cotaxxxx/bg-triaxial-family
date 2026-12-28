---
title: "The Sphere and Just One More"
subtitle: "Spheroids Whose Centre Stays Stationary When the Density Is Tilted"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "Version 1.0 · 29 December 2026 · doi:10.5281/zenodo.25729859"
---

## Abstract

From a point inside a convex body, look around at the surface; square the angle between the line of sight and the normal to the surface, and average it, each direction being weighted by the volume of the thin cone that spreads from the point to the surface. We call this average the angle energy. By symmetry, the centre of an ellipsoid is always a stationary point of it. In this paper the volume of the cone is replaced by its mass, and the density inside the ellipsoid is tilted in one direction: it is a first-degree function of position that is nowhere negative in the ellipsoid. For most shapes the centre then ceases to be stationary. For which spheroids does it remain stationary however the density is tilted?

There are exactly two. One is the sphere. The other is an extremely thin oblate spheroid whose axis ratio $\lambda_*$ (the length along the axis of rotation divided by the diameter perpendicular to it) lies between 0.007918096115 and 0.007918096116; with a diameter of 1 m it is about 8 mm thick. For these two shapes the centre remains stationary for every direction and every strength of the tilt. For the thin shape the centre is a saddle point, and it remains a saddle point when the density is tilted.

We then replace the square of the angle by other increasing functions of the angle. Under a monotonicity condition the answer is either "the sphere alone" or "the sphere and one more". Which of the two holds is decided only by the growth of the function as the angle approaches a right angle, and the borderline is where the derivative grows like the power 1/3 of the tangent. The square of the angle lies on the side where the second shape exists; −log cos, a cost that has been used in optimal transport, lies on the side where it does not.

The count and the borderline are proved by hand. Only the position of $\lambda_*$ is determined by computer, by interval arithmetic at two points.

## 1 Introduction

**A round lamp.** Picture a round paper lamp hanging in a room. If the light is exactly in the middle, it meets the paper at a right angle everywhere. Move the light, or squash the lamp, and there are places where it meets the paper obliquely. The flatter the lamp is squashed, the more of the paper is met at a grazing angle. We measure this obliqueness, averaged over the whole lamp. Brightness plays no part; only the shape and the place of the light count.

**The angle energy.** Let us put this picture in terms of an ellipsoid. Place a point, the light, inside the ellipsoid and look around at the surface. Depending on where one looks, the line of sight is along the normal or oblique to it. The angle energy is the average over all directions of the square of the angle θ between the two (Figure 1(a)). Each direction is weighted by the volume of the thin cone in that direction. The value is 0 only at the centre of a sphere and is positive in every other case.

![](p5en_fig1_definition.pdf){width=100%}

**Figure 1.** What is measured. Extend a line of sight from the point to the surface and take its angle θ with the normal there. (a) In Papers I to III the weight is the volume of the thin cone. (b) In this paper the weight is the mass of the same cone. The density increases linearly towards the dark side. Schematic cross-section.

Paper I [1] classified all stationary points of this quantity for spheroids, under computational assumptions stated there. Papers II and III [2, 3] moved on to ellipsoids with three different axes. In all of them the inside of the ellipsoid had the same density everywhere.

**The question.** We now tilt the density in one direction, and take as weight the mass of the cone instead of its volume (Figure 1(b)). In the original ellipsoid the centre was stationary because of symmetry. Tilting breaks the symmetry, and one expects the centre to be no longer stationary. **Is there a spheroid whose centre nevertheless remains stationary?**

The sphere is one. At the centre of a sphere the angle is 0 in every direction, so the energy has its minimum there however the density is tilted. Is there any other?

**The answer.** There is exactly one more. Its axis ratio is about 0.0079: with a diameter of 1 m, a thickness of about 8 mm (Theorem 2).

This shape was first found numerically. In a trial that put weights into the computations of Paper I, the value 0.0079180961 came out as an axis ratio for which the centre does not move. Was it an accident, an artefact of the computation, or was there a reason? In looking for one we found two things.

- On the oblate side, the condition that the centre does not move is the vanishing of a single increasing function. So there can be at most one second shape.
- When the square of the angle is replaced by another function, the second shape changes its place, and it may disappear. Under a monotonicity condition the borderline between existence and disappearance is sharp (Theorem 1).

The second point shows that the value 0.0079 depends on how the angle is measured, but that an answer of the form "the sphere and just one more" is not peculiar to the square of the angle.

The heart of this paper is therefore not the value 0.0079 but Theorem 1: there is at most one second shape, and there is a criterion that decides whether it exists. The shape with ratio 0.0079 is the representative example.

**Conventions.** A "point" is a place in the ellipsoid; it has neither size nor mass. The "centre" is the geometric centre of the ellipsoid, not its centre of mass. Tilting the density moves the centre of mass but not the centre. When we say that "the centre does not move", we mean that it is still a stationary point of the angle energy after the density has been tilted. It does not mean that anything gathers at the centre. Gravity plays no part. The density is used only as a weight in the average.

## 2 The energy with a tilted density

**Shape and coordinates.** Let K be the spheroid with semi-axes 1, 1, λ. We call λ > 0 the axis ratio; K is oblate for λ < 1, a sphere for λ = 1 and prolate for λ > 1. The quantities below do not change under a change of size, so this is the same as studying the family of spheroids of fixed volume.

Put L = diag(1, 1, λ) and write the points of K as p = Lq, where q runs through the unit ball. For a point ξ of the unit sphere put

$$
k=1-q\cdot\xi,\qquad \cos\theta=\frac{k}{|L(\xi-q)|\,|L^{-1}\xi|}.
$$

Then θ is the angle between the line of sight from the point Lq to the surface point Lξ and the outer normal there, and 0 ≤ θ < π/2. We write ⟨·⟩ for the uniform average over the unit sphere. If the points of the cone joining Lq to the surface are written L((1−s)q + sξ) with 0 ≤ s ≤ 1, the volume element is proportional to s²k. So k is the density, with respect to ξ, of the share of the total volume taken by the thin cone in the direction ξ, and ⟨k⟩ = 1.

**Measuring the angle.** Let φ be the function by which the angle is measured. The angle energy is the case φ(θ) = θ². For a general φ we assume the following.

> **Assumption (A).** φ(0) = 0. φ is continuously differentiable on [0, π/2) and twice continuously differentiable on (0, π/2). $\varphi'$ > 0 on (0, π/2). For some 0 < η ≤ 1, $\varphi'(\theta)$ = O($\theta^{\eta}$) and $\varphi''(\theta)$ = O($\theta^{\eta-1}$) near zero.

It is not required that φ be finite at the right angle. The energy measured by φ is E(q) = ⟨k φ(θ)⟩.

**The density.** Take a unit vector e and 0 < |ε| ≤ 1. With the position y in K pulled back to the ball by x = $L^{-1}$y, consider the density

$$
\rho(x)=1+\varepsilon\,e\cdot x .
$$

It is nowhere negative. In the coordinates of the ball the density increases in the direction of εe, and |ε| is the strength of the tilt. The coordinates of the ball are used only to keep the formulas short: e·x is also a first-degree function of y, and every non-constant density of first degree that is nowhere negative in K takes this form once it is divided by its mean. The average of φ(θ), weighted by the mass of the thin cone with apex Lq in each direction, is denoted by $E_\varepsilon(q)$.

**Lemma 1.** Under Assumption (A), put $B(q)=\tfrac13qE(q)+\langle\xi k\varphi(\theta)\rangle$. Then

$$
E_\varepsilon(q)=E(q)+\tfrac34\,\varepsilon\,e\cdot B(q).
\tag{1}
$$

With $C_{ij}=\partial B_j/\partial q_i(0)$,

$$
E_\varepsilon(0)=E(0),\qquad \nabla E_\varepsilon(0)=\tfrac34\,\varepsilon\,C\,e .
\tag{2}
$$

If λ ≠ 1, the second derivatives at the centre do not change either: $D^2E_\varepsilon(0)=D^2E(0)$.

*Proof.* The points of the cone are (1−s)q + sξ with 0 ≤ s ≤ 1, and the volume between s and s + ds is proportional to s² ds. The ratio of mass to volume is

$$
W=3\int_0^1\bigl[1+\varepsilon e\cdot((1-s)q+s\xi)\bigr]s^2\,ds=1+\frac{\varepsilon}{4}\,e\cdot(q+3\xi).
$$

From ⟨kξ⟩ = −q/3 we get ⟨kW⟩ = 1, hence $E_\varepsilon=\langle kW\varphi(\theta)\rangle$, and rewriting this gives (1). Replacing (q, ξ) by (−q, −ξ) changes neither k nor θ, so E is even and B is odd. Now (2) and the last statement follow from B(0) = 0 and from the vanishing of the second derivatives of an odd function at the centre.

We check that differentiation may be taken inside the average. Put F = kφ(θ) and n = $L^{-1}\xi/|L^{-1}\xi|$, and let V(q, ξ) be the part of L(ξ−q) perpendicular to the normal. V is of first degree in q, and tan θ = |V| $|L^{-1}\xi|$/k. The function φ may be infinite at the right angle, but for fixed λ and q close to the centre θ stays away from it. Below, q stays close to the centre, and $K_1$, $K_2$ denote constants that do not depend on q and ξ.

First derivatives. By (A), F is continuously differentiable in q, also where V = 0, and the length of its gradient is at most $K_2|V|^{\eta}$. This is uniformly bounded, so first derivatives may be taken inside the average. The same holds for the sphere.

Second derivatives. Let λ ≠ 1. Where V ≠ 0, the second derivatives are at most $K_2|V|^{\eta-1}$ in size. Put $V_0$ = V(0, ξ) and u = $|\xi_3|$. Then

$$
|V_0|=\frac{|\lambda^{-1}-\lambda|}{|L^{-1}\xi|}\,u\sqrt{1-u^2},\qquad |V(q,\xi)-V_0|\le K_1|q| .
$$

If $|V_0|$ > $2K_1|q|$, then |V| ≥ $|V_0|/2$ on the segment from 0 to q, and the difference of the gradients divided by |q| is at most a constant times $|V_0|^{\eta-1}$. If 0 < $|V_0|$ ≤ $2K_1|q|$, the bounds for the gradient at the two ends show that the same quotient is at most a constant times $|q|^{\eta-1}$, and since η ≤ 1 this is again at most a constant times $|V_0|^{\eta-1}$. The directions with $V_0$ = 0 have measure 0. Since u is uniformly distributed on [0, 1] and $[u\sqrt{1-u^2}]^{\eta-1}$ is integrable, the dominated convergence theorem shows that the second derivatives at the centre exist. The same argument applies to ξF. ∎

Equation (1) is not an approximation for small ε; it holds exactly. The conclusions below therefore do not depend on the strength of the tilt.

**Lemma 2.** C = $C_z$ diag(−1/2, −1/2, 1), and C = 0 when λ = 1. Consequently, the centre remains stationary for some direction e and some ε ≠ 0 if and only if it does so for all e and ε, and both are equivalent to $C_z$ = 0.

*Proof.* Put q = sξ with a small positive number s. The line of sight keeps its direction, and kφ(θ) is multiplied by 1 − s. Read as a derivative in the direction ξ, this shows that the sum of the diagonal entries of C is E(0) − E(0) = 0. By reflection in the three coordinate planes, the off-diagonal entries vanish. By exchanging the x and y axes, the first two diagonal entries are equal. For the sphere all three are equal, hence zero. ∎

We call $C_z$ the **response of the centre**. The question has become: find all λ with $C_z$ = 0.

## 3 The response of the centre as a single integral

Let λ ≠ 1 and put

$$
\beta=1-\lambda^2,\qquad H=\Bigl|\frac1\lambda-\lambda\Bigr|,\qquad
Q(v)=\frac{\varphi'(\arctan v)}{2v(1+v^2)},\qquad w(t)=\frac{1}{\sqrt{1-2t}},
$$

$$
J_j(H)=\int_0^{1/2}t^{2+j}\,Q(Ht)\,w(t)\,dt\quad(j=0,1),\qquad m(H)=\frac{J_1(H)}{J_0(H)} .
$$

Since H > 0, $J_0$ and $J_1$ are finite. The integrand of $J_0$ is positive and t runs between 0 and 1/2, so 0 < m < 1/2.

**Lemma 3.**

$$
C_z=\frac{2\beta}{3\lambda^2}\,J_0(H)\,S(\lambda),\qquad
S(\lambda)=4\lambda^2-1+5(1-\lambda^2)\,m(H).
\tag{3}
$$

*Proof.* Let q = 0 and put u = |$\xi_3$|, $t=u\sqrt{1-u^2}$ and A = 1 − βu². A computation gives tan θ = Ht, and the logarithmic derivative of cos θ with respect to $q_3$ is $\xi_3$(λ²/A − 1) = −$\xi_3$β(1−u²)/A. Hence

$$
C_z=\int_0^1\Bigl[\bigl(\tfrac13-u^2\bigr)\varphi(\theta)+\frac{\beta t^2}{A}\,\frac{\varphi'(\theta)}{Ht}\Bigr]du .
$$

Integrate the first term by parts, using the primitive u(1−u²)/3. The boundary terms vanish. Putting the two terms together, we obtain

$$
C_z=\frac{2\beta}{3\lambda^2}\int_0^1t^2\,Q(Ht)\,\bigl[4\lambda^2-1+5\beta u^2\bigr]\,du .
$$

The function φ remains only inside Q; it does not enter the square bracket.

Put u = sin ψ and pair ψ with π/2 − ψ, which give the same t. The two points have weights cos ψ and sin ψ, so the mean of u² within the pair is

$$
\frac{\sin^2\psi\cos\psi+\cos^2\psi\sin\psi}{\cos\psi+\sin\psi}=\sin\psi\cos\psi=t .
$$

Moreover (cos ψ + sin ψ)dψ = w(t)dt. Substituting gives (3). ∎

Equation (3) splits the response of the centre into three factors. The factor β vanishes for the sphere. The factor $J_0/\lambda^2$ is always positive. What remains, S(λ), decides the answers other than the sphere.

**Corollary 4.** For every φ satisfying Assumption (A):

- $C_z$ < 0 for λ > 1 (prolate);
- $C_z$ > 0 for 1/2 ≤ λ < 1.

Hence any answer other than the sphere lies in 0 < λ < 1/2.

*Proof.* If λ > 1, then β < 0 and m < 1/2 give S > 4λ² − 1 + (5/2)(1−λ²) = (3/2)(1+λ²) > 0. If 1/2 ≤ λ < 1, then 4λ² − 1 ≥ 0 and m > 0 give S > 0. ∎

**For an elongated spheroid, however the angle is measured within Assumption (A), tilting the density always makes the centre non-stationary.** The way of measuring matters only on the oblate side.

## 4 The main theorem

Put

$$
A_\varphi(\theta)=2\cos^2\theta+\sin\theta\cos\theta\,\frac{\varphi''(\theta)}{\varphi'(\theta)} .
$$

This is the logarithmic slope $vP'(v)/P(v)$ of the function

$$
P(v)=v^3Q(v)=\frac{v^2}{2(1+v^2)}\,\varphi'(\arctan v),
$$

read at v = tan θ.

Since also $P(v)=\tfrac12\sin^2\theta\,\varphi'(\theta)$, $A_\varphi$ tells at which power of tan θ this quantity is growing at the given angle. The next condition says that this power does not increase as the angle increases.

> **Condition (M).** $A_\varphi$(θ) is non-increasing on 0 < θ < π/2.

**Theorem 1.** Let φ satisfy Assumption (A).

1. For the sphere, the centre remains stationary for every direction and every strength of the tilt.
2. If φ also satisfies Condition (M), there is at most one spheroid other than the sphere whose centre does not move. It exists if and only if
$$
\varphi'(\theta)=o\bigl((\tan\theta)^{1/3}\bigr)\qquad(\theta\to\pi/2),
\tag{4}
$$
and then it is oblate, with 0 < λ < 1/2.

*Proof.* Part 1 is Lemma 2. We prove part 2. By Corollary 4 it is enough to study the zeros of S on 0 < λ < 1.

**At most one.** Let $\mu_H$ be the probability measure obtained by normalising the integrand of $J_0$. Then m(H) is the mean of t under $\mu_H$. Put b(v) = $vQ'(v)/Q(v)$; then b(v) = $A_\varphi$(arctan v) − 3, and b is non-increasing by (M). By (A), Q(v) and $vQ'(v)$ are $O(v^{\eta-1})$ near zero, so for H > 0 we may differentiate with respect to H inside the integrals. Differentiating the quotient gives

$$
H\,m'(H)=\frac12\iint(t-s)\,\bigl[b(Ht)-b(Hs)\bigr]\,d\mu_H(t)\,d\mu_H(s)\le0 .
$$

For 0 < λ < 1, H = 1/λ − λ decreases as λ increases, so

$$
S'(\lambda)=\lambda(8-10m)+5(1-\lambda^2)\,m'(H)\,\frac{dH}{d\lambda}\ \ge\ \lambda(8-10m)\ >\ 3\lambda\ >\ 0 ,
\tag{5}
$$

where the last step but one uses m < 1/2. So S is strictly increasing on 0 < λ < 1 and has at most one zero.

**Existence.** Since S(1/2) > 0, there is a zero if and only if the limit of S as λ → 0 is negative. As S(0+) = −1 + 5 m(∞), we have to compare m(∞) with 1/5.

Let α be the limit of $A_\varphi$ as θ → π/2; by (M) it is a finite number or −∞. We show that

$$
m(\infty)=\begin{cases}0&(\alpha\le0)\\[2pt]\dfrac{\alpha}{2\alpha+1}&(\alpha>0).\end{cases}
\tag{6}
$$

The density of $\mu_H$ is proportional to P(Ht)w(t)/t. For p > 0 we compare it with the density proportional to $t^{p-1}w(t)$. Integrating the derivative of $t^p\sqrt{1-2t}$ from 0 to 1/2 shows that the mean of t under the latter is p/(2p+1). The ratio of the two densities is proportional to $P(Ht)/t^p$, whose logarithmic slope is $A_\varphi$(arctan Ht) − p. The difference of the means equals the covariance, under the comparison measure, of t and the ratio of the densities. Written as a double integral as above, this shows that the mean under $\mu_H$ is at most that of the comparison measure if the ratio is non-increasing, and at least that if it is non-decreasing.

If α > 0, take p = α. The ratio is non-decreasing, so m(H) ≥ α/(2α+1) for every H.

For the upper bound take p larger than max(α, 0). There is a $v_0$ beyond which $A_\varphi$ < p. Restrict both densities to t ≥ $v_0$/H. There the ratio is non-increasing, so the restricted mean is at most that of the restricted comparison measure. Removing small t from $\mu_H$ does not lower the mean, and the restricted mean of the comparison measure returns to p/(2p+1) as H → ∞. Letting p tend to max(α, 0) we obtain (6).

Now m(∞) < 1/5 is equivalent to α < 1/3. **When α = 1/3 we have S(0+) = 0, but S is strictly increasing, so S > 0 for 0 < λ < 1 and there is no zero.**

Finally we show that α < 1/3 is equivalent to (4). If α < 1/3, choose p with α < p < 1/3 and p > 0; then P(v) = O($v^p$). If α ≥ 1/3, then $P(v)/v^{1/3}$ is positive and non-decreasing and does not tend to 0. Since P(v)/$\varphi'(\arctan v)$ → 1/2 as v → ∞, P may be replaced by $\varphi'$. ∎

![](p5en_fig2_S.pdf){width=92%}

**Figure 2.** S(λ) for four ways of measuring the angle. All increase to the right. Where a curve crosses zero there is a second shape, marked by a dot. Only −log cos θ stays positive up to the left end and does not cross zero. Floating-point computation; not used in the proofs.

**Why the neighbourhood of the right angle?** Choose a point of the surface at random according to the volume of the cones seen from the centre. As the shape becomes thinner, tan θ = Ht grows without bound for almost every point; that is, the line of sight meets the surface at a grazing angle. How heavily grazing directions are counted decides the sign of the response for thin shapes. Under Condition (M), if the growth near the right angle is moderate, the sign changes somewhere on the way to thinness, and the place where it changes is the second shape. If the growth is too steep, the sign never changes, however thin the shape.

## 5 The square of the angle

**Theorem 2.** For φ(θ) = θ², that is, for the angle energy, there are exactly two spheroids whose centre does not move when the density is tilted: the sphere, and one oblate spheroid with

$$
0.007918096115<\lambda_*<0.007918096116 .
$$

For λ = $\lambda_*$, whatever the direction e and the strength 0 < |ε| ≤ 1, the centre is a non-degenerate saddle point of index 1: the energy has a maximum at the centre along the axis of rotation and a minimum there in the two perpendicular directions.

*Proof.* With v = tan θ,

$$
A_\varphi=\frac{2}{1+v^2}+\frac{v}{(1+v^2)\arctan v} .
$$

The first term is decreasing. The numerator of the derivative of the second is (1−v²) arctan v − v, which is always negative: for 0 < v < 1 because arctan v < v, and for v ≥ 1 because the first term is not positive. So (M) holds. Since $\varphi'$ = 2θ is finite at the right angle, (4) holds as well. By Theorem 1 there is exactly one oblate shape.

The position of $\lambda_*$ is determined by showing, with interval arithmetic, that $J_0S$ < 0 at the left end of the interval and $J_0S$ > 0 at the right end (Section 7). By the monotonicity (5) of S, the zero lies between them.

The type of the centre follows from Lemmas 5.1 and 5.2 of Paper I [1]. It is proved there by hand that, for all 0 < λ ≤ 1/32, the second derivatives at the centre before tilting, taken in the coordinates q of the ball, are at most −6λ/55 along the axis of rotation and at least λ/24 in the two perpendicular directions. $\lambda_*$ lies in this range. By Lemma 1 the second derivatives do not change when the density is tilted, and at $\lambda_*$ the first derivatives remain 0. ∎

In Theorem 2 the count and the position are proved within this paper. Only the type of the centre rests on the two lemmas of Paper I. The main theorem of Paper I involves computational assumptions, but these two lemmas do not depend on them.

One may call this a kind of **stability** of an extremely thin shape, but the word needs care. What does not move is the place of the stationary point; the centre is not the bottom of a valley. If one moves slightly away from the centre along the axis of rotation, the energy decreases.

## 6 Measuring the angle in other ways

We apply Theorem 1 to examples. All of them satisfy (A) and (M). Where $\varphi'$ tends to zero faster than θ, η in (A) may be taken to be 1; in the last row η = min(c, 1).

| φ or $\varphi'$ | $A_\varphi$ (v = tan θ) | α | second shape | its axis ratio (approx.) |
|:-----------------|:-------------------------|:------:|:----------:|:-------------|
| θ² | (2 + v/arctan v)/(1+v²) | 0 | yes | 0.0079181 |
| θ³ | (2 + 2v/arctan v)/(1+v²) | 0 | yes | 0.0052981 |
| θ⁴ | (2 + 3v/arctan v)/(1+v²) | 0 | yes | 0.0039541 |
| 1 − cos θ | 3/(1+v²) | 0 | yes | 0.0108191 |
| sin² θ | (3−v²)/(1+v²) | −1 | yes | 0.0632241 |
| −log cos θ | 1 + 2/(1+v²) | 1 | no | |
| $\varphi'$ = $(\tan\theta)^c$, c > 0 | c + 2/(1+v²) | c | only for 0 < c < 1/3 | Figure 3 |

The axis ratios are approximate values computed in double precision; except for θ² they are not certified.

The function −log cos θ was used by Bertrand [4] as the cost between a direction and a normal, when he solved the problem of finding a convex body with prescribed curvature by optimal mass transport. For small θ it is nearly θ²/2, and it becomes infinite at the right angle. Near the sphere the two differ, to leading order, only by the constant factor 1/2, but for thin shapes the answers part. **Measured by −log cos θ, the sphere is the only spheroid whose centre does not move.**

![](p5en_fig3_threshold.pdf){width=92%}

**Figure 3.** Axis ratio of the second shape when $\varphi'$ = $(\tan\theta)^c$. As c approaches 1/3 from below, the shape becomes thinner without limit and disappears. The curve and the three dots (c = 0.1, 0.2, 0.3) are approximate floating-point values; the position 1/3 of the dashed line comes from Theorem 1.

**Corollary 5.** Let $\lambda_c$ be the axis ratio of the second shape for $\varphi'$ = $(\tan\theta)^c$, 0 < c < 1/3. Then

$$
0<\lambda_c<\sqrt{\frac{1-3c}{3(1+2c)}} .
$$

In particular $\lambda_c$ → 0 as c approaches 1/3 from below.

*Proof.* Since $A_\varphi=c+2/(1+v^2)\ge c$, the comparison in the proof of Theorem 1 gives m(H) ≥ c/(2c+1) for every H. For 0 < c < 1/3 we have 5c/(2c+1) < 1, so

$$
S(\lambda)\ge4\lambda^2-1+\frac{5c}{2c+1}(1-\lambda^2)>-\frac{1-3c}{2c+1}+3\lambda^2 .
$$

Inserting $S(\lambda_c)=0$ gives the inequality. ∎

**Without Condition (M).** Half of the existence statement survives, but the criterion fails.

**Theorem 3.** Let φ satisfy Assumption (A).

1. If condition (4) holds, then even without (M) there is at least one oblate spheroid, other than the sphere, whose centre does not move.
2. The behaviour of $\varphi'$ near the right angle alone does not decide whether there is a second shape. There is a φ whose derivative agrees exactly with that of −log cos θ near the right angle, and for which at least two spheroids other than the sphere have a centre that does not move.

*Proof.* We first prove part 1. Put $G_0=H^3J_0$, $G_1=H^3J_1$ and $U=G_0-2G_1$. Then

$$
U(H)=\int_0^{1/2}P(Ht)\sqrt{1-2t}\,\frac{dt}{t}>0,\qquad H\,U'(H)=G_1(H),
$$

the second by integration by parts. By (A), P(v) = O($v^{2+\eta}$) near zero, and by (4), $P(v)/v^{1/3}$ → 0 as v → ∞; so $P(v)/v^{1/3}$ is bounded. Dominated convergence with a constant times $t^{-2/3}\sqrt{1-2t}$ gives $U(H)/H^{1/3}$ → 0. Suppose there is no zero. Then S > 0 for 0 < λ < 1, by S(1/2) > 0 and continuity. Writing S of (3) in terms of $G_1$ and U we get

$$
0<G_0\,S=(4\lambda^2-1)\,U+3(1+\lambda^2)\,H\,U' ,
$$

and hence

$$
\frac{d\log(U/H^{1/3})}{d\log H}>-\frac{5\lambda^2}{3(1+\lambda^2)}\ge-\frac{5}{3H^2} ,
$$

where the last step uses Hλ = 1 − λ² < 1. The right-hand side is integrable with respect to d log H on H ≥ 1, so $U/H^{1/3}$ stays above a positive number. This contradicts its convergence to 0.

Now part 2. Fix 0 < $\lambda_0$ < 1/2 and put $H_0$ = 1/$\lambda_0$ − $\lambda_0$. Take 0 < $t_1$ < $t_2$ < (1−4$\lambda_0^2$)/(5(1−$\lambda_0^2$)) and a smooth function χ ≥ 0 that is positive exactly in the interval ($H_0t_1$, $H_0t_2$). For κ > 0 define φ by φ(0) = 0 and $\varphi'(\theta)$ = tan θ + κχ(tan θ). At λ = $\lambda_0$, $J_0S$ is of first degree in κ, and the coefficient of κ is negative, because 4$\lambda_0^2$ − 1 + 5(1−$\lambda_0^2$)t < 0 for the values of t at which the added part counts. So S($\lambda_0$) < 0 if κ is large. Fix such a κ.

Next let λ → 0, that is, H → ∞. The added part counts only where Ht lies in a fixed bounded interval, so its contribution to $J_j$ is $O(H^{-3-j})$. For −log cos θ itself, Q(v) = 1/(2(1+v²)), and

$$
H^2J_j\to\frac12\int_0^{1/2}t^j\,w(t)\,dt=\begin{cases}1/2&(j=0)\\1/6&(j=1).\end{cases}
$$

The added part vanishes faster. Hence m → 1/3 and S(0+) = 2/3 > 0. Since also S(1/2) > 0, there is at least one zero on each side of $\lambda_0$. ∎

**A concrete example.** With v = tan θ, let $B(v)=\bigl(4(v-0.15)(0.45-v)/0.3^2\bigr)^3$ for 0.15 < v < 0.45 and B = 0 elsewhere, and take $\varphi'(\theta)=\tan\theta+1000\,B(\tan\theta)$. For tan θ ≥ 0.45 its derivative is exactly that of −log cos θ. The value of S is about 0.61 at λ = 0.001, about −0.37 at λ = 0.05 and about 0.72 at λ = 0.49, so its sign changes twice. This example was constructed by Copilot, which read a draft of this paper. The values are approximate and are not used in the proof of Theorem 3.

## 7 Computation and checks

**Where a computer was used.** The proofs of the theorems use a computer only to place $\lambda_*$ in an interval of width $10^{-12}$. The count "exactly two" is proved by hand.

**Method.** At the two ends λ = 7918096115/$10^{12}$ and 7918096116/$10^{12}$ we determine the sign of

$$
J_0S=\int_0^1T^2\,Q(HT)\,\bigl[4\lambda^2-1+5(1-\lambda^2)T\bigr]\,dr,\qquad T=\frac{1-r^2}{2} .
$$

This form is obtained by putting t = T and $r=\sqrt{1-2t}$, which removes the singularity of w at the end. The interval of integration is divided into 128 equal parts, and the 48-point Gauss–Legendre rule is used on each. The values are enclosed in 192-bit interval arithmetic (Arb [5]). The error of the rule is at most $2^{-86}$, by a bound on ellipses in the complex plane around the parts. The nearest singularities of the integrand are at $r=\sqrt{1\pm2i/H}\approx1\pm i/H$, about 0.0079 away from the real axis. The ellipses (Bernstein ellipses with parameter 2) extend only about 0.0029 from the real axis and so avoid them.

| End | Interval enclosing $J_0S$ | Sign |
|:-----|:--------------------------------------------|:-----:|
| left | [−5.072813412099, −5.072813409513] × $10^{-17}$ | negative |
| right | [3.388128089474, 3.388128092060] × $10^{-17}$ | positive |

The numbers in the table are the recorded intervals, rounded outward. Both are far beyond the threshold ±$2^{-70}$ ≈ ±8.5 × $10^{-22}$ fixed in advance.

**A second route.** At the same time a second program enclosed the integral before pairing (the formula in the middle of the proof of Lemma 3), in a different variable and by a different method (Taylor expansion on each part, interval arithmetic on integers only). Both programs were written by the same implementing role; they share no computational component, only a file of constants such as the number of subdivisions. The two enclosures intersect at both ends. A checker, written separately from both, verified in rational arithmetic the conditions on nodes and weights, the error bounds, the sums of the recorded partial integrals, and the signs. The checker does not recompute the partial integrals themselves.

**Procedure.** The plan and the code were fixed in commits, audited and approved, and then run once. The tests used other shapes, λ = 1/200, 1/100 and 1/3. The recorded CPU time is 0.896 seconds in total.

**Checks of the proofs by hand.** The proofs of Theorems 1 and 3 and of the count in Theorem 2 were written by the design role; the implementing role and the auditing role each derived them again from the definitions. The type of the centre in Theorem 2 is quoted from lemmas of Paper I; the two roles checked the conditions of the quotation against the original text. The auditing role had obtained the borderline 1/3, the conclusion for −log cos θ and the table of examples (except the rows θ³ and θ⁴) before and separately from the design role, and the two agreed. The rows θ³ and θ⁴ were added by the auditing role and checked by the implementing role. The limit in Corollary 5 was added by the auditing role while writing the manuscript and confirmed independently by the design and implementing roles; the proof and the bound given in the text are due to the implementing role.

**Computation by an outside reader.** Copilot (Microsoft), which read a draft, derived again from the definitions the weight of Lemma 1, the formula of Lemma 3 and the "at most one" of Theorem 1, retraced the proof of Theorem 3 along the lines of the manuscript, and computed $\lambda_*$ to high precision. It agreed with a separate computation by the auditing role to more than 45 decimal places. The value begins $\lambda_*$ ≈ 0.00791809611559955661. As this is not interval arithmetic, it is not a guaranteed value.

## 8 Relation to earlier work

To the author's knowledge, spheroids for which the centre remains stationary for the angle energy under a tilt of the density have not been studied before. The search was limited, and this is not a claim that no such work exists.

**Quantities that depend on an interior point.** One line of work selects a "centre" of a convex body as the interior point that maximises the average of a function of the distance to the surface (Moszyńska [6]). O'Hara [7] constructed a family of centres from potentials given by powers of the distance. When these potentials are rewritten as integrals over the surface, the same cone-volume weight as in this paper appears; the difference is whether it is multiplied by a power of the distance or by a function of the angle with the normal. The main concern of these studies is whether the centre is unique. Sakata [8] studies conditions for uniqueness, and examples of non-convex figures with more than one centre.

**Directions and normals.** The map that assigns to a direction the normal at the corresponding point of a convex surface is studied in the Gauss image problem (Böröczky et al. [9]). Bertrand [4] used the angle between these two directions as a cost. As seen in Section 6, his cost lies on the other side of the borderline of Theorem 1.

**The sphere and one more.** That a quantity which vanishes for the sphere vanishes again for some other special shape is known in other fields too. The splitting of levels in nanocrystals has been reported to vanish possibly at a finite deformation as well as for the sphere (Semina et al. [10]); that shape depends on the material. So the phenomenon "one more besides the sphere" is not new in itself. There is also a precedent for the way of showing that a zero is unique: Goffeng, Helsing and Sundqvist [11] deduced from the monotonicity of a demagnetising factor that a certain eigenvalue for oblate spheroids vanishes at exactly one axis ratio. That eigenvalue, however, does not vanish for the sphere. What this paper shows is that for the present quantity there are exactly two such shapes, and which condition decides whether the second exists.

## 9 Scope and open problems

**What is shown.** For spheroids whose density is tilted by a first-degree function of position, we have determined, for a wide range of ways of measuring the angle, how many shapes keep their centre stationary. For the square of the angle we have also determined the position of the second shape and the type of its centre. The type of the centre rests on Lemmas 5.1 and 5.2 of Paper I.

**What is not shown.**

- *Ellipsoids with three different axes.* The theorems concern spheroids only.
- *Densities that are not of first degree.* We have not studied densities that vary in a curved way.
- *Stationary points other than the centre.* How they change when the density is tilted is not treated.
- *The type of the centre for functions other than θ².* That the centre of the second shape is a saddle point is shown only for θ².
- *Axis ratios for functions other than θ².* The values in Section 6 are approximate.
- *A formula for* $\lambda_*$. We do not know whether it can be written in terms of known constants.

**Next problems.**

1. For ellipsoids with three different axes, how many shapes keep their centre stationary? The condition depends on the direction of the tilt, and we expect a different curve for each direction.
2. Can Condition (M) be replaced by a weaker one?
3. How do the stationary points other than the centre, and the gradient flow, change when the density is tilted? The flow without a tilt was studied in Paper IV [12].

## How the work was done, and the use of AI

This work was carried out by one author and several AI systems with divided roles. The author posed the questions, approved the plans and decided whether to adopt the results, and is responsible for the content. Design, implementation, execution and auditing were assigned to AI systems in separate conversations. Design and execution used the same model, but in separate conversations, and the executing role only ran the fixed code once by a prescribed procedure.

- **Design** (ChatGPT Codex, GPT-6.3 Astra, OpenAI): proofs of Theorems 1 to 3 and design of the interval computation.
- **Implementation** (Claude Code, Claude Opus 5.6, Anthropic): independent check of the proofs by hand, code of the interval computation, checker.
- **Execution** (ChatGPT Codex, GPT-6.3 Astra, OpenAI): computation on the research computer.
- **Auditing** (Claude, Claude Opus 5.6, Anthropic): audit of derivations, code and results, numerical experiments, drafting of this manuscript.
- **Literature** (Perplexity): search for earlier work.

The auditing role also wrote the manuscript, so the audit is not independent of it. Drafts were read, besides the design and implementing roles, by Gemini (Google), Muse (Meta) and Copilot (Microsoft), which took no part in the interval computation of this paper or in the writing, and their comments were taken into account. The computation and the example that Copilot contributed as a reader are described in Sections 6 and 7. This is not external peer review. The paper has not yet been peer reviewed.

No AI system is an author. The author checked the complete Japanese manuscript and approved its publication on 28 December 2026. The auditing role translated this English version from the approved Japanese version.

## Data and code

Repository: <https://github.com/cotaxxxx/bg-triaxial-family>

| Item | Commit |
|:-------------------------------|:---------------------------------------------|
| Proof that there are just two; design of the computation | `04a993e89e0038b088d4c1dcf2e6bf4f3f01babd` |
| Independent check and bundle of the computation | `fd162690cb486417a98c30cee9638b00c4891459` |
| Result of the computation | `b0c516936a6a2079356d193cf3634afd616a37db` |
| Type of the centre | `058d2206b8b5e36bc133e563bd0734e669cdeceb` |
| Proof for general ways of measuring | `5c2e2c8b412fb78752e5de3adc56346da751dff2` |
| Its independent check | `287d2cf1d288dc28dcfaf5ceb7529860aa1f4f53` |
| Comments on the draft (design role) | `678f5f860b7cfd4fa7c73570e114713f4582db7d` |
| Comments on the draft (implementing role) | `143e46966dfedae172885251c60451142f266e6a` |
| Audit records, drafts, comments of outside readers | `3a622f9bdd4095477c06cc6d94bebd470a7e2bdd` |

The Zenodo record of this paper also contains a reproduction archive with the designs, the bundle, the result, the records of the checks and the code of the figures. The README of the bundle describes a procedure by which anyone can run the computation again.

## References

[1] K. Furuta, *Saddle pairs, a saddle circle, and nothing else: stationary points of an angle energy across all spheroid shapes*, Version v1.0, Zenodo, 2026. doi:10.5281/zenodo.24495446

[2] K. Furuta, *A Map of the Angle Energy on Triaxial Ellipsoids: Four Threshold Curves of Stationary Points, with Reproduction Code and an Interactive Viewer*, Version 1.0, Zenodo, 2026. doi:10.5281/zenodo.24581453

[3] K. Furuta, *One, Three, Five, and Nothing Outside: Stationary Points of an Angle Energy on Triaxial Ellipsoids*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25695235

[4] J. Bertrand, Prescription of Gauss curvature using optimal mass transport, *Geom. Dedicata* 183 (2016), 81–99. doi:10.1007/s10711-016-0147-3

[5] F. Johansson, Arb: Efficient Arbitrary-Precision Midpoint-Radius Interval Arithmetic, *IEEE Trans. Comput.* 66 (2017), 1281–1292. doi:10.1109/TC.2017.2690633

[6] M. Moszyńska, Looking for selectors of star bodies, *Geom. Dedicata* 83 (2000), 131–147. doi:10.1023/A:1005208712952

[7] J. O'Hara, Renormalization of potentials and generalized centers, *Adv. Appl. Math.* 48 (2012), 365–392. doi:10.1016/j.aam.2011.09.003

[8] S. Sakata, Experimental investigation on the uniqueness of a center of a body, *Ann. Polon. Math.* 118 (2016), 149–171. doi:10.4064/ap4047-12-2016

[9] K. J. Böröczky, E. Lutwak, D. Yang, G. Zhang, Y. Zhao, The Gauss image problem, *Comm. Pure Appl. Math.* 73 (2020), 1406–1452. doi:10.1002/cpa.21898

[10] M. A. Semina, O. O. Druzhinina, A. A. Golovatenko, A. V. Rodina, Exciton fine structure in nanocrystals: effect of cuboidal and spheroidal shapes, arXiv:2608.24663, 2026.

[11] M. Goffeng, J. Helsing, M. Sundqvist, Finding geometric criteria for negative eigenvalues of the Neumann–Poincaré operator, arXiv:2611.09739, 2026.

[12] K. Furuta, *What Stays and What Leaves: How Angle Energy Determines the Fate of Points in Triaxial Ellipsoids*, Version 1.0, Zenodo, 2026. doi:10.5281/zenodo.25728481

\newpage

## Appendix. Title and abstract in Japanese

\begingroup\jafont\XeTeXlinebreaklocale "ja"\XeTeXlinebreakskip=0pt plus 1pt

**球と、もう一つだけ**

**密度を片寄せても中心が動かない回転楕円体**

凸体の内部の点から表面を見回し、視線と表面の法線とのずれの角を二乗し、点を頂点として表面へ広がる細い錐の体積を重みにして平均した量を、角度エネルギーと呼ぶ。楕円体の中心は、対称性から、いつもこの量の停留点である。本論文は、錐の体積の代わりに錐の質量を重みにして、楕円体の中の密度を一方向へまっすぐ片寄せる。密度は、場所の一次式で表され、楕円体の中で負にならないものとする。すると、たいていの形で中心は停留点でなくなる。片寄せても中心が停留点のままでいる回転楕円体はどれか。

答えは、ちょうど二つである。一つは球で、もう一つは、軸比（回転軸の方向の長さを、それに垂直な直径で割った値）$\lambda_*$ が 0.007918096115 と 0.007918096116 の間にある、極端に薄い扁平な形である。直径を 1 m とすれば、厚みは約 8 mm である。この二つでは、どの向きへ、どの強さで片寄せても、中心は停留点のままである。薄いほうの形では、中心は鞍点であり、片寄せても鞍点のままである。

次に、角の二乗を、角のほかの増加関数に替える。ある単調性の条件の下で、答えは「球だけ」か「球と、もう一つ」のどちらかになる。どちらになるかは、角が直角に近づくときの増え方だけで決まり、境目は、導関数が正接の 1/3 乗で増える所にある。角の二乗は「もう一つ」が現れる側にあり、最適輸送で使われた −log cos は現れない側にある。

個数と境目は手で証明する。$\lambda_*$ の位置だけは、二点での区間計算で決める。

\endgroup
