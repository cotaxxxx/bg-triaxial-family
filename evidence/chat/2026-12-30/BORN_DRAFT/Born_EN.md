---
title: "Born on the Surface, Parting Inside and Out"
subtitle: "What a Stationary Point Does at the Surface Is Decided by How Flat the Surface Is"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "Draft 0.7 · 30 December 2026 · unpublished"
---

## What this paper shows

Make a ball squarer, little by little. At a certain moment two points are born at the middle of each of the six faces, both at once and exactly on the surface. One moves a little way in, the other a little way out. Sharpen the ball instead, and in the computation only one point comes, from far away, and passes through the surface.

![](figures/fig1_EN.png){width=88%}

**Figure 1.** The same ball, sharpened towards the left and squared towards the right. Above: sections through the centre, with the stationary points on the axes. An axis is a line through the middle of a face of the cube; in the octahedron the same line passes through a corner. Below: the distance of the stationary points from the centre, with the surface at 1. The number p says how flat the tip of the axis is: 1 for the octahedron, 2 for the ball and ∞ for the cube; the horizontal position is 1 − 1/p. The values 1.26 and 5.26 belong to this way of changing the shape (Section 5) and are different for others. Stationary points are counted only on the half-axis from the centre outward, and the centre is left out. The curves are floating-point computations.

Look around at the surface of a body from a point, and average how obliquely the line of sight meets the surface: this gives the point a value. The obliqueness is measured by a logarithm, and when the point is outside the body, faces seen from behind are counted with a minus sign (Section 2). Read the value as the height of land, and there is a landscape both inside and outside the body. A stationary point is a point where the slope is 0.

1. **Squared: born on the surface.** Stationary points appear as a pair; one goes a little way in, the other a little way out. Neither goes off to infinity.
2. **Sharpened: passing through.** In the computation there is one stationary point. It comes from far away, passes through the surface and moves towards the centre, but does not reach it.
3. **What decides is how flat the surface is.** Suppose that the surface leaves its tangent plane like the p-th power of the distance from the point of contact. Change the shape in such a way that the flatness varies without jumps, and look on the axis, close to the surface. From a round point (p = 2) up to just before p = 4, a stationary point passes through as one. If p is larger than 4, a pair is born (or, when the change is run backwards, the two meet and vanish).

Walk straight out from the centre through the middle of a face (Figure 2). In the ball the value rises all the way. As the ball is made squarer, the slope weakens exactly at the surface and for one moment is flat. Make it squarer still, and that place turns into a descent: a hill is left inside the body, and a valley outside it.

![](figures/fig2_EN.png){width=78%}

**Figure 2.** The value along the axis through the middle of a face (difference from the centre, floating-point computation). For the ball it rises all the way. At the birth it is flat for a moment at the surface. For the cube there is a descent across the surface, with one hill and one valley.

That a stationary point comes from far away when the ball is sharpened can be read from the slope far away, taken as positive when the value rises outward. Sharpen the ball however little, and the slope far away becomes negative; square it however little, and it becomes positive. The ball is exactly at the border. That the curves in Figure 1 are connected from end to end is something seen by computation. What is proved concerns the ball and the ball very slightly sharpened, the passage through the surface, and the cube. It is also proved that after the birth of the pair every shape has at least one stationary point inside and at least one outside. Section 9 lists what is proved and what is computed.

## 1 Introduction

**Question.** What happens when a stationary point arrives at the surface of a body?

The earlier paper [1] showed that when an ellipsoid is flattened, two stationary points on opposite sides of the centre each come from outside, through the surface, into the inside. (In the present paper a "pair" means something else: two points at the same face, one inside and one outside.) The surface of an ellipsoid is round everywhere. What if a face becomes flatter and flatter? At a truly flat face, like that of a cube, the slope becomes infinite at the surface, and a stationary point cannot even come near the face. Between the round surface, which can be crossed, and the flat face, which cannot be approached, there must be a border.

**Answer.** The border is at flatness 4. Beyond it the surface is no longer a way through but a place where stationary points are born.

**Earlier work.** That an equilibrium meeting a boundary can either continue as one or meet another and vanish (or, read backwards, be born with it) is known for piecewise-smooth dynamical systems, where the two cases are called persistence and nonsmooth fold [2], [3], [4]. For the field of gravity and rotation of asteroids, computations have shown pairs of equilibrium points vanishing on the surface as the spin or the density changes [5], [6]. So the birth of a pair on a surface is not in itself new. In [2]–[4] the equations on the two sides of the boundary are given, each of them smooth. In [5] and [6] the shape of the body determines the field, but the computations concern individual bodies. Here we show that on an axis, when the type of the surface point is kept, **the flatness of the surface decides** which of the two cases occurs: one for flatness between 2 and 4, the other for flatness larger than 4. Within the range of our search we found no paper stating that flatness separates the two.

## 2 The quantity

Let K be a convex body in three dimensions, V its volume, ∂K its surface and n the outward unit normal. The base point q may be anywhere in space. For a point x of the surface put h = (x − q)·n, and consider

$$F(q)=\frac{1}{3V}\int_{\partial K}h\,\Bigl(-\log\frac{|h|}{|x-q|}\Bigr)\,dS \tag{1}$$

(where h = 0 the integrand is taken to be 0). Here |h|/|x − q| is |cos θ|, where θ is the angle between the line of sight and the normal, and h dS/3 is the signed volume of the cone with apex at the base point. For ellipsoids, paper [1] showed that when the base point is outside, two conventions fix this way of measuring uniquely among averages of a product of a continuous weight, which depends only on the share of the cone, and a function of the angle alone. One convention is that the signed volumes of the cones always add up to the volume of the body; the other is that an angle seen from behind is read like the same angle seen from the front. Here we use the same way of measuring for convex bodies.

The divergence theorem gives $\int_{\partial K}h\log|x-q|\,dS=3\int_K\log|x-q|\,dx+V$, and $\int_{\partial K}n\,dS=0$. Hence at every q for which log|h| is integrable on ∂K,

$$3V\,\nabla F(q)=\int_{\partial K}n\log|h|\,dS+3\,\nabla_q\!\int_K\log|x-q|\,dx. \tag{2}$$

In the second term on the right, the kernel of the second derivative has size |x − q| to the power −2, which is integrable in three dimensions, so this term is continuously differentiable even across the surface. **Everything special that happens at the surface comes from log|h| in the first term.**

## 3 The slope beside the surface

**Flatness.** Take a point x₀ of the surface, let n₀ be the outward normal there and y the coordinates in the tangent plane. Near x₀ let the surface lie at depth g(y) below the tangent plane. For p > 2 we say that x₀ has **flatness p** if there is a positively homogeneous function $g_p$ of degree p, with $g_p(y)>0$ for y ≠ 0, such that for k = 0, 1, 2

$$D^k(g-g_p)(y)=o(|y|^{p-k})\qquad(y\to0) \tag{3}$$

The surface is assumed to be twice continuously differentiable near x₀ except at x₀ itself. A round point corresponds to p = 2; the larger p is, the flatter the point.

Take the point q = x₀ − e n₀ at depth e (e > 0 inside, e < 0 outside), and write f(e) = n₀·∇F(q) for the slope in the direction of the normal.

**Theorem 1.** Let x₀ have flatness p > 2 and let m be the area of the region $\{(p-1)g_p<1\}$. Then

$$\begin{aligned}f(e)&=f(0)+C\,e^{2/p}+o(e^{2/p})&&(e\downarrow0),\\ f(e)&=f(0)+C\cos\tfrac{2\pi}{p}\,|e|^{2/p}+o(|e|^{2/p})&&(e\uparrow0),\end{aligned}$$

$$C=\frac{\pi m}{3V\sin(2\pi/p)}>0. \tag{4}$$

*Proof.* Near x₀ we have n·n₀ dS = dy, and with G(y) = y·∇g(y) − g(y), h equals G + e times a positive number independent of e. Since K is convex and g(y) > 0 for y ≠ 0, the supporting plane at x₀ touches the body at no other point, so h has a positive lower bound away from x₀. Hence (2) gives

$$3V\,(f(e)-f(0))=\int_{|y|<\delta}\log\Bigl|1+\frac{e}{G(y)}\Bigr|\,dy+O(|e|). \tag{5}$$

Put $y=|e|^{1/p}s$. By (3), $G(y)/|e|\to(p-1)g_p(s)$, so the integral on the right is

$$|e|^{2/p}\Bigl(\int_{\mathbb R^2}\log\Bigl|1\pm\frac{1}{(p-1)g_p(s)}\Bigr|\,ds+o(1)\Bigr)$$

(+ inside, − outside). Inside, the integrand is bounded by a constant times $\log(1+c|s|^{-p})$, so the limit may be taken under the integral. Outside, the logarithm is infinite on the ring where G = |e|. Along a ray, $\partial_rG=r\,\partial_r^2g$, which by $\partial_r^2g_p=p(p-1)g_p/r^2$, by (3) and because $g_p$ has a positive lower bound on the unit circle, is at least $c\,r^{p-1}$. So after rescaling, the set where |G/|e| − 1| < η has width at most a constant times η, and the integral near the ring is uniformly small. Again the limit may be taken.

By homogeneity the area of the region $\{(p-1)g_p<v\}$ is $m v^{\alpha}$ with α = 2/p. The remaining integrals are therefore m times

$$\int_0^\infty\log\Bigl(1+\frac1v\Bigr)\alpha v^{\alpha-1}dv=\frac{\pi}{\sin\pi\alpha},\qquad \int_0^\infty\log\Bigl|1-\frac1v\Bigr|\alpha v^{\alpha-1}dv=\pi\cot\pi\alpha \tag{6}$$

(integration by parts reduces them to integrals of 1/(1 ± v), which are well known [7]). ∎

The ratio of the outer to the inner coefficient is cos(2π/p). **It is negative if p is smaller than 4 and positive if p is larger.** This is where the border 4 comes from.

If condition (3) is weakened to a condition on the values alone (k = 0), the outer formula can fail. Give the surface a sequence of small flat pieces converging to x₀: as q approaches along the normal a plane that extends one of them, f → −∞. The inner formula needs only convexity and the condition with k = 0.

## 4 Passing through or being born

Consider a family of convex bodies $K_t$; as t moves, the shape changes. Let every $K_t$ have, about the same axis, either a rotational symmetry of order at least three or two perpendicular planes of reflection. Then on the axis the slope has only the component along the axis. The axis meets the surface at two points. Choose one of them, continuously in t, call it x₀(t), and write a(t) = f(0; t) for the slope there.

**Assumption (H).** The $K_t$ are convex bodies with interior points and move continuously with t (in the Hausdorff distance). The function a(t) is continuous and a(0) = 0. Near t = 0 the flatness p(t) of x₀(t) is continuous in t, with p = p(0) > 2, and (3) holds uniformly in t. The function $g_p$ moves continuously with t, uniformly on the unit circle. Moreover, for some γ > 0, the Hölder seminorms of order γ of the second derivatives of the rescaled functions $R^{-p(t)}g(R\,\cdot)$ on the ring 1/2 ≤ |s| ≤ 2 are bounded uniformly for small R and for t.

The $K_p$ of Section 5 satisfy (H) with t = p − p\*. There the depth of the surface is $g=1-(1-s)^{1/p}$ with $s=|y_1|^p+|y_2|^p$, and $g_p=s/p$. Since g is an analytic function of s, (3) holds uniformly in p; for p near 5 the second derivatives of $|y_i|^p$ are Hölder continuous, with uniform estimates.

**Theorem 2.** Assume (H), and let a(t) change sign at t = 0. There are positive numbers e₀ and t₀ such that for |t| < t₀, at the points x₀(t) − e n₀(t) of the axis with |e| < e₀:

- **If 2 < p < 4**, there is always exactly one stationary point. It is inside for a < 0, on the surface for a = 0, and outside for a > 0.
- **If p > 4**, there are exactly two for a < 0, one inside and one outside; for a = 0 there is only the one on the surface; for a > 0 there is none.

Hence, if p > 4 and a goes from positive to negative, a pair of stationary points is **born on the surface** and parts inside and out. If the change runs the other way, the two meet on the surface and vanish.

*Proof.* Differentiate (5) with respect to e: $3V f'(e)$ is the sum of $\int_{|y|<\delta}dy/(G+e)$ (a principal value outside) and a term bounded uniformly in t (since $K_t$ moves continuously, the lower bound of h for |y| ≥ δ and the derivative of the second term of (2) are controlled uniformly in t). Rescale in the same way. By (H) the density of area with respect to G/|e| is uniformly Hölder continuous near the ring G = |e|, so the principal value too converges uniformly, and

$$f'(e)=\frac2p\,C_\pm\,|e|^{2/p-1}\,\mathrm{sgn}(e)\,(1+o(1)),\qquad C_+=C,\quad C_-=C\cos\frac{2\pi}{p}$$

holds uniformly in t if p(0) ≠ 4 (here p and C are the values at t). Since 2/p − 1 < 0, the bounded term does not matter if e₀ is small. Inside, f increases as we leave the surface. Outside, it also increases as we leave the surface if p > 4, and decreases if p < 4. So for p < 4, f is an increasing function of e and has at most one zero. For p > 4, f is smallest at the surface and increases on both sides, so there is one zero on each side if the minimum a is negative, and none if it is positive. The zeros exist because a is small and by the intermediate value theorem. ∎

Figure 2 draws this as a hillside. The slope is weakest at the surface; when it turns into a descent there, a hill appears before it and a valley after it. After the birth, the two stationary points lie where rising changes to falling and falling to rising. At the moment of the birth there is no such change, only a single point of the surface where the slope is 0. That one point splits, and a descent opens in between.

**Corollary (just after the birth).** Let p > 4, a(t) = −a₁t + o(t) with a₁ > 0, and (p(t) − p(0)) log|t| → 0. For t > 0 the distances of the two stationary points from the surface satisfy

$$d_{\text{in}}\sim\Bigl(\frac{a_1t}{C}\Bigr)^{p/2},\qquad d_{\text{out}}\sim\Bigl(\frac{a_1t}{C\cos(2\pi/p)}\Bigr)^{p/2},\qquad \frac{d_{\text{out}}}{d_{\text{in}}}\to\Bigl(\cos\frac{2\pi}{p}\Bigr)^{-p/2}>1. \tag{7}$$

Since p/2 > 2, the speed relative to the surface starts from 0. **Just after the birth the outer point is always the farther one.**

**Remarks.** (i) If the flatness is p only at the moment t = 0 and the point is round before and after, Theorem 2 need not hold. There are families, merely continuous in t, for which the number changes as 2, 1, 2. (ii) Theorem 2 counts points on the axis. We do not claim here that there are no other stationary points nearby in three dimensions. For that it would be enough, for instance, that the second derivatives across the axis are nondegenerate, with uniform estimates.

## 5 From the ball to the cube

The body

$$K_p=\{|x|^p+|y|^p+|z|^p\le1\}$$

is the ball for p = 2 and becomes the cube as p → ∞. Its point (0, 0, 1), the middle of a face, has flatness exactly p. We write (0, 0, ζ) for a point of the axis.

**Theorem 3.** For p ≥ 2 there is only one p at which the slope at the point (0, 0, 1) is 0. Call it p\*. Then 5.2 < p\* < 5.33; the slope is positive for p < p\* and negative for p > p\*.

Since p\* > 4, Theorem 2 shows that when p passes p\*, a pair of stationary points is born on the surface at the middle of each of the six faces. Numerically, p\* = 5.26343102876.

*Proof.* Let A be the area of the section $\{|x|^p+|y|^p<1\}$, put $w=(1-|x|^p-|y|^p)^{1/p}$, ρ² = x² + y² and $v=w^{p-1}$, and write E for the uniform average over the section. Combining the contributions of the upper and the lower side, 3Vf/A at the point (0, 0, 1) is

$$\Phi(p)=\tfrac32E\log\frac{\rho^2+(1+w)^2}{\rho^2+(1-w)^2}-E\log\frac{1+v}{1-v} \tag{8}$$

Under E, $U=(|x|^p+|y|^p)^{2/p}$ is uniformly distributed on [0, 1]. With $S=U^{p/2}$ we have $v=(1-S)^a$, a = 1 − 1/p.

(i) *Φ > 0 for 2 ≤ p ≤ 3.* We can write ρ² = U/N² with $N=(\cos^p\varphi+\sin^p\varphi)^{1/p}$, where φ runs from 0 to π/4 with weight proportional to $N^{-2}$. Using $w\ge\omega:=\sqrt{1-U}$, U + w² ≥ 1, v ≤ w, (1 − v)/S ≥ a, E log(1 + ω) = 1/2 and −E log S = p/2, we get Φ ≥ 5/2 − p/2 + 3E log N + log a. Since E log N decreases with p and $-E\log N\le2^{1/3}\log2/(3\pi)<0.0927$ at p = 3, taking the values at p = 3 for −p/2 and 3E log N and the value −log 2 at p = 2 for log a, we see that the right-hand side is larger than 0.028.

(ii) *Φ′ < 0 for 3 ≤ p ≤ 7.3.* The quantity averaged in the first term of (8) decreases when the horizontal distance ρ increases. As the exponent p grows, the changes of ρ and of the weights of the average act to decrease this term, and the change of w acts to increase it. Estimating from above only the remaining changes, those of w and v, we find that Φ′(p) is at most the integral in the single variable U
$$\Gamma(p)=E\Bigl[\tfrac32\Bigl(\frac{2}{1+w}+\frac{2(1-w)}{U+(1-w)^2}\Bigr)\partial_pw-\frac{2\,\partial_pv}{1-v^2}\Bigr].$$
We divided [3, 7.3] into intervals of width 1/200 and checked by interval arithmetic, which encloses the rounding errors as well, that Γ < −0.111 on each of them.

(iii) *Φ < 0 for p ≥ 7.3.* From log(1 + v) ≥ (1 − S) log 2, ρ² + (1 + w)² ≤ 6, −E log ρ² ≤ 1, v ≥ 1 − S and −E log S = p/2 we get $\Phi\le\frac32(1+\log6)-\frac p2-\frac{p\log2}{p+2}$. The right-hand side decreases with p and is negative at p = 7.3.

(iv) The same interval arithmetic gives Φ(5.2) > 0.016 and Φ(5.33) < −0.018.

By (i)–(iv) there is exactly one zero, and it lies in (5.2, 5.33). ∎

Parts (ii) and (iv) are proofs by computer; the programs are in the records. The checking role wrote them, and the audit role ran them in another environment with the same result.

**What follows.** Table 1 gives the positions of the stationary points after the birth (floating-point computations; ratios and gaps are computed from the values before rounding; two separately written programs agree to all digits shown).

**Table 1.** Distance from the centre of the stationary points on the axis through the middle of a face (surface = 1).

| p | inner point | outer point | distance ratio (outer ÷ inner) | gap |
|:---------|:--------|:--------|:-----------------------|:--------|
| at the birth | 1 | 1 | 13.87 (limit, formula (7)) | 0 |
| 5.5 | 0.99994 | 1.00067 | 10.7 | 0.0007 |
| 6 | 0.99927 | 1.00520 | 7.1 | 0.0059 |
| 8 | 0.99303 | 1.02374 | 3.4 | 0.0307 |
| 20 | 0.96340 | 1.05295 | 1.4 | 0.0895 |
| cube | 0.92692 | 1.06499 | 0.89 | 0.1381 |

At first the outer point is far ahead. As the body becomes squarer the inner point catches up; at about p = 82 the two points are equally far from the surface, and for the cube the inner point is the farther from the surface. The ratio of the distances just after the birth is decided by the flatness of the surface alone; what happens later is decided by the shape of the whole body. In the range computed, the gap only widens.

Figure 3 shows the paths of the two points, with both distance from the centre and value. The vertical axis is the difference F(ζ) − F(0) from the value at the centre. Within the range of the figure the curve sinks as the body becomes squarer, and near the surface it sinks more outside than inside. That is why the part in between turns into a descent. Once born, the two points first fall straight down together. They leave the surface at the same time, but at first the outer point moves away more, and the inner point catches up later. (Far beyond the range of the figure there are places where the value rises as the body becomes squarer.)

![](figures/fig3_EN.png){width=78%}

**Figure 3.** The place of the birth and the two final places in the cube. The thick lines are the paths along which the two points descend. The triangle only joins the three places as a guide to the eye and is not the path (floating-point computation).

Why the two paths bend in this way, and why they end at these two places, is not known (Section 8).

## 6 Other shapes, other flatness

**Other shapes.** Theorems 1 and 2 are not limited to the cube. Table 2 gives computations in which a ball or a spheroid is changed into a box, a cylinder or a regular tetrahedron. For every shape, if p is smaller than 4 when a stationary point arrives at the surface, it passes through; if p is larger, a pair is born.

**Table 2.** The p at which a stationary point is on the surface, and what happens (floating-point computations). Heights of boxes and cylinders are relative to a width of 1. The last column gives, for the final shape (p → ∞), the distances of the inner and the outer stationary point from the centre, with the face at 1.

| final shape | p at the surface | what happens | final position (inner / outer) |
|:----------------------|:------------|:-----------------------|:--------------------|
| box, height 0.6 | 2.24 | passes through | 0.669 / 1.220 |
| cylinder, height 0.6 | 2.65 | passes through | 0.779 / 1.164 |
| regular tetrahedron | 3.75 | passes through | 0.593 / 1.239 |
| box, height 0.8 | 4.06 | born on the surface | 0.861 / 1.113 |
| cylinder, height 0.8 | 4.57 | born on the surface | 0.905 / 1.082 |
| cube | 5.26 | born on the surface | 0.927 / 1.065 |
| cylinder, height 1 | 5.85 | born on the surface | 0.950 / 1.046 |
| box, height 1.5 | 7.53 | born on the surface | 0.977 / 1.022 |
| cylinder, height 1.5 | 8.20 | born on the surface | 0.984 / 1.015 |

What happens before and after a stationary point reaches the surface depends on the shape (computation).

- *Box and cylinder of height 0.6.* One point is just outside the surface from the start, in the spheroid (p = 2), and passes through the surface into the inside as the body becomes squarer. The other comes from far away once p exceeds 2.
- *Regular tetrahedron.* At p ≈ 3.743 a pair is born just outside the surface, and one of the two passes through the surface into the inside at p ≈ 3.755.
- *Box and cylinder of height 0.8.* The point that was outside at the start and a point coming from far away meet and vanish between p = 2.035 and 2.04. Later, after p has passed 4, a new pair is born on the surface.

In every case p equals the flatness of the tip of the axis. The boxes are $|x|^p+|y|^p+|z/c|^p\le1$ and the cylinders $(x^2+y^2)^{p/2}+|z/c|^p\le1$, where c is the relative height. For the tetrahedron, let $n_1,\dots,n_4$ be the normals of the faces and $u_i=(3\,n_i\cdot x+1)/4$; the body is $\sum_i\phi(u_i)\le1$, where $\phi(u)=u^p$ for u ≥ 0 and $\phi(u)=\bigl((\frac12+\frac1p)|u|\bigr)^p$ for u < 0. It is a ball for p = 2 and becomes the regular tetrahedron as p → ∞. For the tetrahedron we look at the half-axis towards the middle of one face. The values of p for the tetrahedron depend on this choice of family.

**Other flatness.** Here we assume that at the chosen end of the axis the type of flatness and the estimates are kept uniformly in the family, and that a(t) is continuous and changes sign at t = 0. Speeds are relative to the moving surface.

- *1 < p < 2 (a somewhat pointed tip).* In a section through the axis the second derivative blows up like $r^{p-2}$. Here flatness is defined by requiring (3) only for derivatives along each ray from x₀, uniformly in the direction, and requiring that the Hölder seminorms on 1/2 ≤ s ≤ 2 of the second derivatives in s of the rescaled functions $R^{-p}g(Rs\,\omega)$ be bounded uniformly in R and in the direction ω ($K_p$ satisfies this). Then f is differentiable across the surface, and its derivative is continuous in (e, t). If its derivative B is not 0, a stationary point on the axis passes through as one, and if a′(0) ≠ 0 its speed is not 0. The special case B = 0 requires a look at the term $|e|^{2/p}$ and is not treated here.
- *p = 2 (a round point).* Let κ > 0 be the Gaussian curvature. If the surface is a little smoother (for instance, if its second derivatives are Hölder continuous), the derivative of f with respect to e is $\frac{2\pi}{3V\sqrt{\kappa}}\log\frac{1}{|e|}+O(1)$ both inside and outside. A stationary point passes through as one, and if a(t) = O(t), its speed perpendicular to the surface is 0 at the moment of passing. This concerns the direction perpendicular to the surface, on the axis. What was seen on the axes of ellipsoids [1] always happens at a round point. **On an axis of an ellipsoid no stationary points are ever born on the surface, because the surface is round.**
- *p = 4 (the border).* The leading term outside vanishes, and the next term decides. If g = g₄ + g₆ + … (g₆ homogeneous of degree six, no term of degree five, the rest of higher degree, with estimates for the derivatives as well), a pair is born when $K_4=\frac{5}{108V}\int_0^{2\pi}g_6/g_4^2\,d\omega$ (an integral over the unit circle) is positive, and a point passes through when it is negative. Both cases occur for actual convex bodies (the construction is in the records).
- *p = ∞ (a flat face).* For a polyhedron, |∇F| becomes infinite as q approaches any point of the plane that extends a face, not only points of the face itself, and on that plane F is not differentiable. Let q₀ be such a point, x₁ an interior point of K, and w = q₀ − x₁. For every face plane through q₀ we have $n_i\cdot w>0$, so w·∇F → −∞. Hence stationary points cannot cross a face. This is why, in the cube, the inner and the outer point stay away from the surface.
- *Smooth shapes.* On a surface that can be differentiated any number of times, the flatness in the sense of (3) is an even number. At flatness 4, if there is no term of degree five and K₄ ≠ 0, the sign of K₄ decides, and a pair may be born. The smallest flatness for which Theorem 2 always gives a pair is 6.

For certain polyhedra, the function ½ Σ ℓ log ℓ, built inside the polyhedron from the affine functions ℓ that define its faces, is known in toric geometry [8], [9]. The exponent 2/p at a flat point is known for the areas of sections [10]. Signed volumes of cones for an outside base point have also been used before [11].

## 7 The sharpened side, and the slope far away

In the same $K_p$, lower p from 2 to 1 (the regular octahedron). This time the stationary point is not born on the surface but comes from far away. The sign of the slope far away tells whether there is a stationary point far away.

**The formula on the axis.** In the notation of Section 5, 3Vf/A at the point (0, 0, ζ) with ζ > 0 is

$$\mathcal G(\zeta;p)=\tfrac32E\log\frac{\rho^2+(\zeta+w)^2}{\rho^2+(\zeta-w)^2}+E\log\Bigl|\frac{1-\zeta v}{1+\zeta v}\Bigr| \tag{9}$$

For 1 < p < ∞ and ζ = 1 this is (8).

**Theorem 4 (the slope far away).** For fixed p and ζ → ∞, the leading term of 3Vf/A is as follows.

| p | leading term | sign |
|:-------------------------|:---------------------------------------------------|:-----------|
| 1 ≤ p < 3/2 | $-\bigl(2E[w^3]+\frac23E[v^{-3}]\bigr)\,\zeta^{-3}$ | negative |
| p = 3/2 | $-\frac83\,\zeta^{-3}\log\zeta$ | negative |
| 3/2 < p < 2 | $\frac{2\pi}{p}\cot\frac{\pi}{2(p-1)}\;\zeta^{-p/(p-1)}$ | negative |
| p = 2 (ball) | $\frac{8}{15}\,\zeta^{-3}$ | positive |
| 2 < p < ∞ | $\frac{2\pi}{p}\cot\frac{\pi}{2(p-1)}\;\zeta^{-p/(p-1)}$ | positive |
| cube | $4\,\zeta^{-1}$ | positive |

**In this family the ball is exactly where the sign changes.** Sharpen it however little, and the slope far away becomes negative; square it however little, and it becomes positive.

*Proof.* Let 1 < p < ∞. Exchanging coordinates shows that $E[w\rho^2]=\frac23E[w^3]$, and with this the first term of (9) expands as $6E[w]\zeta^{-1}-2E[w^3]\zeta^{-3}+O(\zeta^{-5})$. Put b = 1/(p − 1). The density of v is $2b\,\tau^b(1-\tau^{1+b})^{2/p-1}$ (0 < τ < 1). A beta integral gives $E[v^{-1}]=3E[w]$, so with $J(s)=\log|(1-s)/(1+s)|+2/s$ the terms in $\zeta^{-1}$ cancel, and

$$\mathcal G=E[J(\zeta v)]-2E[w^3]\zeta^{-3}+O(\zeta^{-5})$$

Here J(s) is O(1/s) as s → 0 and $-\frac{2}{3s^3}+O(s^{-5})$ as s → ∞. On the part v ≤ 1/2 put s = ζv (the rest is $O(\zeta^{-3})$). If b < 2, the leading term is $2b\,\zeta^{-1-b}\int_0^\infty s^bJ(s)\,ds$, and integration by parts and a well-known integral give $\int_0^\infty s^bJ(s)\,ds=\frac{\pi}{1+b}\cot\frac{\pi b}{2}$. Since b/(1 + b) = 1/p, this is the formula in the table. If b > 2, $E[v^{-3}]$ is finite, and the behaviour of J at infinity gives the term in $\zeta^{-3}$. For b = 2 a logarithm is added. For b = 1 (the ball) the coefficient is 0, and the closed form

$$\mathcal G(\zeta;2)=\frac{1}{4\zeta^2}\Bigl\{6\zeta^3-2\zeta-(\zeta^2-1)(3\zeta^2+1)\log\frac{\zeta+1}{|\zeta-1|}\Bigr\} \tag{10}$$

(with the limiting value 1 at ζ = 1) gives $\frac{8}{15}\zeta^{-3}$. For p = 1 we have v = 1, and the result follows directly from the same expansion. For the cube v = w = 1, and the term in $\zeta^{-1}$ does not cancel. ∎

**Theorem 5.** For the stationary points on the axis with ζ > 0, the following hold.

(a) If p > p\* (including the cube), there is at least one stationary point inside, and at least one outside at a finite place. For the cube there is exactly one stationary point inside and exactly one outside.

(b) If 1 ≤ p < 2, there is at least one stationary point.

(c) As p tends to 2 from below, the stationary points of (b) go away to infinity. If p is close enough to 2 there is exactly one, and its distance from the centre is
$$\zeta\sim\frac{16}{15\pi^2}\cdot\frac{1}{2-p}. \tag{11}$$

(d) For 1 < p < 2 there is only one p at which the slope at the surface is 0. Call it p₁; then 1.25 < p₁ < 1.262. For 1 < p < p₁ there is at least one stationary point inside, and for p₁ < p < 2 at least one outside. When p passes p₁, a stationary point passes through the surface as one, and **its speed is not 0**.

Numerically, p₁ = 1.2553520171524, and the speed there is dζ/dp = 0.334.

*Proof.* (a) The slope is negative at the surface (Theorem 3; for the cube it tends to −∞ at the surface) and positive far away (Theorem 4), so for the outside the intermediate value theorem applies. For the inside, look at the slope near the centre. There 3Vf is proportional to ζ, with the factor $\int_K|x|^{-2}dx-2\int v\,dx\,dy$. For p ≥ 2, $K_p$ contains the unit ball, so the first term is at least 4π > 12.5; the area of the section is at most 4, so the second is at most 8 in size. Hence the slope is positive near the centre, and it is negative at the surface.

*The inside of the cube.* Let 0 < ζ < 1 and put y = ζ², D = 1 + ρ². Then

$$\frac{1-y}{2}\,\frac{\partial\mathcal G}{\partial\zeta}=3E\Bigl[\frac{1-y}{D-y}\Bigl(1+\frac{4y(D-1)}{(D-y)^2}\Bigr)^{-1}\Bigr]-1$$

The right-hand side decreases with y; it is positive at y = 0, because D < 3, and tends to −1 as y → 1. So $\mathcal G$ rises from 0 at the centre, turns to falling only once, and tends to −∞ at the surface. It has exactly one zero.

*The outside of the cube.* For 1 < ζ ≤ 4/3 put t = ζ − 1. Covering the square by a disc of radius $\sqrt2$ gives $\frac{\partial\mathcal G}{\partial\zeta}\ge\frac{2}{\zeta^2-1}-\frac{3\pi}{4}\,t\log\bigl(1+\frac{2}{t^2}\bigr)>0$. For ζ ≥ 4/3 put x = 1/ζ: the first term of $\mathcal G/x$ is at least 6/(1 + 5x²/3), and the second is at most (4/3) log 7 in size, so $\mathcal G>0$. Hence there is only one zero.

(b) The factor near the centre is the same as in (a). For 1 ≤ p < 2, $K_p$ contains the ball of radius $1/\sqrt3$, so the first term is at least $4\pi/\sqrt3>7.25$; the area of the section is at most π, so the second is at most 2π < 6.29 in size. Hence the slope is positive near the centre, and it is negative far away (Theorem 4). For p = 1 the slope tends to −∞ as the surface is approached from inside, so there is a stationary point inside.

(c) For the ball, (10) shows that the slope is positive for all ζ > 0. (For ζ > 1, the derivative of $2x^2\mathcal G$ with respect to x = 1/ζ is $4x[(1+x^2)\,\mathrm{artanh}\,x-x]>0$; for ζ < 1, the first term is larger than 4ζ/(1 + ζ²) and the second is at most 2ζ in size.) On a bounded range everything is continuous in p, including the ratio of the slope to ζ at the centre, so for each fixed M there is no stationary point with 0 < ζ ≤ M once p is close enough to 2 from below. Far away, $\mathcal G=c(p)\zeta^{-p/(p-1)}+e(p)\zeta^{-3}+O(\zeta^{-4})$ holds uniformly in p, and also after differentiation (shown below), with $c(p)\sim-\frac{\pi^2}{2}(2-p)$ and $e(2)=\frac{8}{15}$. The balance of the two terms gives (11). The sign of the derivative at the balance is determined, so there is only one.

*The remainder.* Put x = 1/ζ and write the density of v as $2b\,\tau^bD(\tau)$ with $D(\tau)=(1-\tau^{1+b})^{2/p-1}$. We may take b close to 1. Split D into 1 and D − 1. For the part 1, extend the integral of J to infinity and subtract the tail. For the part D − 1, add and subtract 2/(3s³) to J(s). This gives
$$e(p)=-2E[w^3]+\frac{4b}{3(2-b)}-\frac{4b}{3}\int_0^1\tau^{b-3}(D(\tau)-1)\,d\tau,$$
which is continuous in p and equals 8/15 for b = 1, where D = 1. For τ < 2x put τ = xs; since $|D-1|+|\tau D'|=O(\tau^{1+b})$, the rest is $O(x^{2+2b})$ there. It is $O\bigl(x^5\int_{2x}^{1/2}\tau^{2b-4}d\tau\bigr)$ for 2x ≤ τ ≤ 1/2 and O(x⁵) for τ ≥ 1/2. The same estimates hold after differentiating in x and multiplying by x. As b is close to 1, all of these are bounded by O(x⁴).

(d) Consider the Φ of (8), first for 1 < p ≤ 1.006. Since ρ² + w² ≤ 1, ρ² ≥ U/2 and E[−log U] = 1, the first term is at most (3/2)(log 8 + 1). Since 1 − v ≤ −a log(1 − S) and S ≤ √U, Jensen's inequality shows that the second term is at least −log a − log(3/2) in size. Together, Φ ≤ 5.03 + log(1 − 1/p) < 0. Next, we checked by interval arithmetic that Φ′ > 0 on [1.006, 1.35] and Φ > 0 on [1.35, 2]. The same interval arithmetic gives Φ(1.25) < −0.003 and Φ(1.262) > 0.008, so there is exactly one zero, and it lies in (1.25, 1.262). This is the checking role's proof; the design role also proved, with different estimates and a different program, that there is only one zero. The statements about inside and outside follow from the intermediate value theorem as in (b). For 1 < p < 2 the derivative of $\mathcal G$ with respect to ζ is continuous in (ζ, p) across the surface (Section 6). The derivative of the first term of (9) at ζ = 1 is $3E\bigl[\frac{1+w}{\rho^2+(1+w)^2}-\frac{1-w}{\rho^2+(1-w)^2}\bigr]\le3$, so its value there is at most $3-2E[v/(1-v^2)]$. Let 1.25 ≤ p ≤ 1.262. For S ≤ 1/2 we have $v\ge2^{-a}\ge0.865$, and since 1 − v is a convex function of S, $1-v\le0.269\,S$; hence $2v/(1-v^2)\ge3.44/S$. As $E[1/S\,;\,S\le1/2]\ge1.75$, the derivative is smaller than 3 − 6, hence negative. At p₁ we also have Φ′ > 0, so by the implicit function theorem a single local branch of stationary points crosses the surface, with a speed that is not 0. ∎

\Needspace{9\baselineskip}

**Table 3.** Distance from the centre of the stationary point on the sharpened side (surface = 1, floating-point computation). The regular octahedron is p = 1.

| p | 1 | 1.1 | 1.2 | p₁ | 1.3 | 1.5 | 1.8 | 1.9 | 1.99 |
|:-------|:------|:------|:------|:----|:------|:------|:------|:------|:-----|
| distance | 0.776 | 0.897 | 0.974 | 1 | 1.015 | 1.102 | 1.458 | 1.999 | 11.79 |

Together with Theorem 3 this shows that for p > 1, on the chosen half-axis, a stationary point is on the surface at only two values of p, namely p₁ and p\*. At p₁ one point passes through the surface without stopping. That it is connected without a break to the distant point found just below p = 2 is something seen by computation. At p\* two are born on the surface and move apart with a speed that starts from 0.

## 8 Questions left open

This paper has dealt with when and where stationary points are born. About their paths afterwards it shows, in Figure 3, only what was seen by computation. We leave the following questions unanswered.

1. **The way of falling.** Within the range of Figure 3 the curve sinks as the body becomes squarer, and sinks more outside. Can this be proved?
2. **The shape of the paths.** Just after the birth the sideways movement is like the p/2-th power of t. If the fall in value is proportional to t, the sideways movement is proportional to the p/2-th power of the fall. Are the paths after that similar for boxes, cylinders and the regular tetrahedron?
3. **Where they end.** What determines the positions of the two stationary points of the cube (the two lower points in Figure 3)?
4. **The number.** Prove that on the whole half-axis from the centre outward there are no stationary points other than the centre and those of Tables 1 and 3 (this is proved for the cube and for p just below 2).
5. **Other directions.** When and where are stationary points born in the directions of the edges and the corners?

The programs are in the records. Anyone can start from here.

## 9 What has been checked, and how

| content | how it was checked |
|:----------------------------------|:------------------------------------------|
| Theorems 1, 2, 4 and the corollary | proofs by hand, derived independently by the design and the checking role and compared |
| the statements of Section 6 for each flatness | proofs by hand, in the records and not in the text; the formula for K₄ at p = 4 is by the checking role, the construction of actual convex bodies by the design role (review of draft 0.3) |
| Theorems 3 and 5 | proofs by hand, in part with interval arithmetic (Theorem 3 (ii), (iv); Theorem 5 (d)) |
| values of p\*, p₁ and the speed, Tables 1–3, Figures 1–3, movements of points in Section 6 | floating-point computation (not a proof) |
| that on the whole half-axis from the centre outward, the centre excluded, there is exactly one stationary point for 1 ≤ p < 2, none for 2 ≤ p < p\*, and exactly two for p > p\* | computation only; proved for p just below 2, for the ball and for the cube |
| other directions than the axis (edges and corners) | not treated |

## How the work was done, and the use of AI

This research was carried out by one author and several AI systems with separate roles. The author posed the questions, chose the title and decided which results to accept, and is responsible for the content. The question "What happens at the border between inside and outside?" is the author's.

- **Design** (ChatGPT Codex, OpenAI; the model, by the author's setting, is GPT-6.3 Astra): independent derivation of the parts of Theorems 1–5; the decision at the border, flatness 4; the proof that the cube has exactly two stationary points on the half-axis; numerical computation of the outer points.
- **Checking** (Claude Code, Claude Opus 5.6, Anthropic): independent proofs of the parts of Theorems 1–5; counterexamples when assumptions are missing; the interval arithmetic for Theorems 3 and 5 (the proofs used in the text); part of the earlier literature.
- **Audit** (Claude, Claude Opus 5.6, Anthropic): first computations and drafts of proofs, figures, computations for boxes, cylinders and the regular tetrahedron, checking of references, drafting of this paper.
- **Literature** (ChatGPT, OpenAI): search for earlier work.
- **Outside reader** (Gemini, Google): reading of the Japanese draft 0.6 and a check of its formulas by hand; the interval arithmetic, the floating-point computations, the records and the references were not checked. The text was revised where the reader found the words unclear or the proofs too short. The reader pointed out that, except for the cube, the existence of the inner point after the birth had not been proved; the audit role then added the short proof in Theorem 5 (a).

The design and the checking role first recorded their own answers without opening each other's answers or the audit role's proofs, and compared afterwards (by their own statement). The second task was done after the comparison of the first, in which they had read the audit role's drafts; the audit role's note on the second task was opened only after the answers had been recorded. The audit role's drafts contained errors and gaps: numbers of points were derived from an approximation of values alone, the assumptions for the outer formula were insufficient, and the heights of the outer points were computed too roughly. These were found through the two answers and corrected. The design role's proof of Theorem 3 contained one error of sign, which the audit role found; the text uses the checking role's proof of Theorem 3. The reviews of draft 0.3 contained fifteen points in all marked as "must be corrected", and the text was revised accordingly. The values of p for the tetrahedron were confirmed by both roles with separate programs. The final check of draft 0.5 brought six more such points, on the wording of ranges and similar matters, and the text was revised again.

All of these are internal checks and do not count as external peer review. The AI systems are not authors. The checking and the audit role are the same kind of AI and may make the same mistakes.

## Data and code

Repository: <https://github.com/cotaxxxx/bg-triaxial-family>

| item | commit |
|:-------------------------------|:---------------------------------------------|
| first task, answer of the design role | `93bf684a272ebb94cea2858932d33fe3113b5d31` |
| the same, comparison | `eb72663e11e1580f46101938e07cb884cbef88a6` |
| first task, answer of the checking role (interval arithmetic for Theorem 3) | `f16d9244746e59babb0fd3835d60e144d2211765` |
| the same, comparison | `4f2b94089d57bd06faaa9d3e8a3b29e6ba238be2` |
| second task, answer of the design role | `6b60a27f3c2ac6dea0fe792870775879827b980f` |
| the same, comparison | `d6769b9175bf80624c5e8f8d895aa00ae9d72fa6` |
| second task, answer of the checking role (interval arithmetic for Theorem 5) | `a81dfe9ddca9f8f9928f44454716c35c0e358b82` |
| the same, comparison | `8248462d9b026242a3db414e73f2dee162bfd71b` |
| review of draft 0.3 by the design role | `42227a4bd614dc774f766f8d1924638b9b9a6ea2` |
| the same, by the checking role | `43bb1f137569b9c99c15cf44ea353ef3f6c8034f` |
| final check of draft 0.5 by the design role | `6659011d4dd9e7a97dd5e60c03912054dc81ef31` |
| the same, by the checking role | `dae81ac28c8787d86d1decfbc8aa02d0a31ecf25` |
| search for earlier work | `5856250d7badcccb9ff1f2c3c8709870bf0390d2` |

\begin{flushright}
Experimental Engineer\\
DAYBREAK project\\
Katsushi Furuta
\end{flushright}

## References

[1] K. Furuta, *Squeeze It, and They Come In from Outside: A Pair of Stationary Points of an Ellipsoid Comes from Infinity, Passes through the Surface, and Vanishes at the Centre*, Version 1.0, Zenodo, 2026, doi:\allowbreak{}10.5281/zenodo.25772763.

[2] M. di Bernardo, A. Nordmark, G. Olivar, Discontinuity-induced bifurcations of equilibria in piecewise-smooth and impacting dynamical systems, *Physica D* **237** (2008), 119–136, doi:\allowbreak{}10.1016/j.physd.2007.08.008.

[3] D. J. W. Simpson, A general framework for boundary equilibrium bifurcations of Filippov systems, *Chaos* **28** (2018), 103114, doi:\allowbreak{}10.1063/1.5037947.

[4] D. J. W. Simpson, Nonsmooth folds as tipping points, *Chaos* **35** (2025), 023125, doi:\allowbreak{}10.1063/5.0222291.

[5] Y. Jiang, H. Baoyin, Annihilation of relative equilibria in the gravitational field of irregular-shaped minor celestial bodies, *Planetary and Space Science* **161** (2018), 107–136, doi:\allowbreak{}10.1016/j.pss.2018.06.017.

[6] A. Amarante, O. C. Winter, Surface dynamics, equilibrium points and individual lobes of the Kuiper Belt object (486958) Arrokoth, *Mon. Not. R. Astron. Soc.* **496** (2020), 4154–4173, doi:\allowbreak{}10.1093/mnras/staa1732.

[7] *NIST Digital Library of Mathematical Functions*, Table 1.14.5, <https://dlmf.nist.gov/1.14>.

[8] V. Guillemin, Kaehler structures on toric varieties, *J. Differential Geometry* **40** (1994), 285–309, doi:\allowbreak{}10.4310/jdg/1214455538.

[9] M. Abreu, Kähler geometry of toric manifolds in symplectic coordinates, arXiv:math/0004122.

[10] L. Brandolini, L. Colzani, B. Gariboldi, G. Gigante, G. Travaglini, Discrepancy for convex bodies with isolated flat points, *Rev. Mat. Iberoam.* **36** (2020), 1597–1626, doi:\allowbreak{}10.4171/RMI/1177.

[11] Z. Tang, J. Li, G. Leng, SL(n) contravariant function-valued valuations on polytopes, *Adv. Appl. Math.* **157** (2024), 102693, doi:\allowbreak{}10.1016/j.aam.2024.102693.

\newpage

## Title and summary in Japanese

\begingroup\jafont\XeTeXlinebreaklocale "ja"\XeTeXlinebreakskip=0pt plus 1pt

**表面で生まれて、中と外に分かれる**

**つり合う所が表面で何をするかは、表面の平らさで決まる**

球を、少しずつ四角くしていく。ある所まで来ると、六つの面の真ん中に、それぞれ二つの点が、表面のちょうど上で同時に生まれる。一つは少し中へ、一つは少し外へ離れていく。反対に、球をとがらせていくと、計算では、点は一つだけで、はるか遠くから来て、表面を通り抜ける。

1. **四角くすると、表面で生まれる。** 停留点が組で現れ、一つは少し中へ、一つは少し外へ離れる。どちらも、無限の遠くへは行かない。
2. **とがらせると、通り抜ける。** 計算では、停留点は一つで、遠くから来て表面を通り、中心のほうへ進む。中心には届かない。
3. **分かれ目は、表面の平らさ。** 表面が接平面から、接点からの距離の p 乗で離れるとする。軸の上の、表面のすぐそばでは、平らさが飛ばずに変わるように形を変えるとき、丸い所（p = 2）から p = 4 の手前までは、停留点は一つのまま通り抜ける。p が 4 より大きければ、組で生まれる（逆向きに変えれば、出会って消える）。

\endgroup
