---
title: "One, Three, Five, and Nothing Outside: Stationary Points of an Angle Energy on Triaxial Ellipsoids"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "Version 1.0 · 28 December 2026 · doi:10.5281/zenodo.25695235"
---

## Abstract

For a convex body and a point inside it, the angle energy is the mean square, with respect to cone volume, of the angle between the direction from the point to the boundary and the outer normal there (the radial–normal angle). Paper I of this series classified its stationary points on the family of volume-preserving spheroids. Paper II treated ellipsoids with three different axes and located, as four curves on a map of shapes, the thresholds at which stationary points enter or leave. It did not determine how many stationary points each region of the map has. The present paper determines the number in the whole interior of the ellipsoid.

We write the semi-axes as y ≤ 1 ≤ z and treat only the shapes in the rectangle D = [5/16, 1] × [1, 6]; every statement below concerns this range. All interior stationary points lie on the disk cut out by the plane through the centre perpendicular to the longest axis. For y < 1 they are the centre, at most one pair on the short axis and at most one pair on the middle axis, so that the total is 1, 3 or 5; which of these holds for a given shape is read directly from the map of the four curves. For y = 1 they are the centre and one stationary circle in the equatorial plane when z lies between $b_p$ ≈ 2.065 and $c_p$ ≈ 4.724, and the centre alone otherwise. The volume-preserving triaxial ellipsoids contain the volume-preserving spheroids of Paper I. In what is added, the shapes with three different axes, the stationary circle of the prolate spheroid comes apart into two pairs, and there appear shapes with 5 stationary points and shapes with a pair on the middle axis only, neither of which occurs among spheroids. The number does not change in one direction only: with the long semi-axis fixed at z = 2.31, shapes with 5, 3, 1 and 3 stationary points occur in this order as the short semi-axis decreases, so a pair that has disappeared comes back.

The proof is computer-assisted. It does not follow candidate points one by one; it proves the sign of a single quantity and thereby excludes a large set of candidates at once. The types of the stationary points follow from the same signs as a corollary.

## 1 Introduction

**Starting point.** Paper I [1] treats the family of volume-preserving spheroids

$$
K_\lambda=M_\lambda B,\qquad M_\lambda=\mathrm{diag}(\lambda^{-1/3},\lambda^{-1/3},\lambda^{2/3}),\qquad \lambda>0,
$$

and asks how the number, the dimension and the type of the stationary components change with the shape. Here B is the closed unit ball; the spheroid is oblate for λ < 1, a ball for λ = 1 and prolate for λ > 1. The answer was that, besides the centre, there are only a pair of saddles on the axis for $c_o$ < λ < $b_o$ and a saddle circle in the equatorial plane for $b_p$ < λ < $c_p$ (conditionally on the computational assertions C1 to C6 of that paper).

The present paper asks the same question, as far as the number of stationary points is concerned, for the family of volume-preserving triaxial ellipsoids, which contains that family.

**The question.** Place a point p inside an ellipsoid and look around at the surface. The mean square of the deviation between the line of sight and the surface normal is the angle energy $E_K(p)$. Its value changes as p moves. A point is called stationary if the rate of change is zero in whatever direction one starts to move. By symmetry the centre is always stationary. **How many others are there?** This is the question of the paper.

**The answer.** The number depends on the shape. For shapes with three different axes it is 1, 3 or 5, and it changes on the four curves of Paper II (Figure 1). All stationary points lie on the disk perpendicular to the longest axis. Outside the disk there are none.

**Relation to Paper II.** Paper II [2] moved on to triaxial ellipsoids, which have two free axis ratios, and showed that the shapes at which stationary points enter or leave through the centre or the poles form four curves. What it established, however, concerned only what happens near the curves. Paper II named three conditions that were missing for a count in each region.

| Condition left open in Paper II | Treatment here |
|:-------------------------------------------------------|:-------------------------|
| on each of the short and middle axes, at most one pair of stationary points besides the centre | Proposition A (Section 4) |
| for y < 1, no stationary point in the disk off the two axes | Proposition P (Section 5) |
| no stationary point outside the disk | Proposition I (Section 6) |

**The approach.** We do not search for candidates and examine them one by one. In Proposition A we show that every zero of a function H on the open half-axis, whose zeros are the stationary points there, is a crossing from positive to negative. Two crossings in the same direction cannot follow one another, so there is at most one zero on each of the two positive half-axes. In Propositions P and I we construct in each case one quantity and verify over a large range at once that it is positive. For y < 1, Proposition P uses C > 0 to exclude stationary points in the disk where $q_xq_y$ ≠ 0. For every shape in D, Proposition I uses W > 0 to exclude stationary points where $q_z$ ≠ 0.

**Limits.** Only shapes in D are treated. We count interior stationary points only; points on the surface and shapes outside D are not treated (Section 9).

## 2 Setting

**Shapes.** As in Paper II, the semi-axes (1, y, z) are taken along the x, y and z axes, with 0 < y ≤ 1 ≤ z; x is the middle axis, y the short axis and z the longest axis. Up to similarity this covers every triaxial ellipsoid. The edge z = 1 consists of oblate spheroids, the edge y = 1 of prolate spheroids, and the corner (1, 1) is the ball. The range of this paper is

$$
D=[5/16,\,1]\times[1,\,6]\ni(y,z),
$$

which is contained in the rectangle [1/4, 1] × [1, 7] of Paper II. In ratios with the short axis as 1, the axes are 1 : s : st with s = 1/y ≤ 16/5 and t = z ≤ 6.

This range was inherited from a computation that had been started earlier. The four thresholds and the crossing point X lie in it, and all six regions of Figure 1 appear. The remainder has simply not been computed; no exception has been found there.

**The angle energy.** For an interior point p of a convex body K and a boundary point x, let θ(p, x) be the angle between x − p and the outer normal n(x) (the normal is defined at almost every boundary point, and at every point of an ellipsoid), and put

$$
E_K(p)=\frac{1}{3|K|}\int_{\partial K}\theta(p,x)^2\,\langle x-p,\,n(x)\rangle\,dS(x).
$$

Write L = diag(1, y, z) and p = Lq with q in the open unit ball. For a point ξ of the unit sphere put

$$
v=\xi-q,\quad k=1-q\cdot\xi,\quad u=\frac{Lv}{|Lv|},\quad n=\frac{L^{-1}\xi}{|L^{-1}\xi|},\quad g=u\cdot n,\quad f(g)=\arccos^2 g .
$$

Then E(q) = ⟨k f(g)⟩, where ⟨·⟩ is the mean over the unit sphere. The stationary points of $E_K$ in the interior of K correspond one-to-one to those of E in the open unit ball. E is even in each of $q_x$, $q_y$ and $q_z$. Below, x, y and z also serve as names of the axes; as numbers, y and z always denote the lengths of semi-axes. The position of a point is written with q.

**The disk.** The section Δ = {$q_z$ = 0, |q| < 1} through the centre perpendicular to the longest axis is called the disk. It is a disk in the coordinates of the unit ball; in the ellipsoid itself it is an ellipse with semi-axes 1 and y (Figure 2). Since E is even, $\partial_{q_z}E$ = 0 holds automatically on Δ.

**Four quantities and four curves.** As in Paper II, for i = y (short axis) and i = x (middle axis) put

$$
A_i=\partial_{q_i}^2E(0),\qquad T_i=\lim_{r\uparrow1}\partial_{q_i}E(r\,e_i).
$$

$A_i$ is a quantity at the centre and $T_i$ a quantity at the end of the axis. The sets of shapes where they vanish are $Z_1$ ($A_y$ = 0), $Z_2$ ($A_x$ = 0), $\partial_1$ ($T_y$ = 0) and $\partial_2$ ($T_x$ = 0). By Theorem 1 of Paper II each of them is a single arc, and $Z_1$ and $\partial_2$ cross at exactly one interior point X (y ≈ 0.6382, z ≈ 2.2966). The end points on the edges are $c_o$ ≈ 0.40796 and $b_o$ ≈ 0.64355 on the oblate side, and $b_p$ ≈ 2.06538 and $c_p$ ≈ 4.7244 on the prolate side.

## 3 Results

For i = y, x put $N_i$ = 1 if $A_i$ > 0 and $T_i$ < 0, and $N_i$ = 0 otherwise.

**Theorem 1 (number in the disk).** Let the shape lie in D with y < 1. The stationary points of E in the disk Δ are the centre, $N_y$ pairs on the short axis and $N_x$ pairs on the middle axis, and no others. Their number is

$$
N=1+2N_y+2N_x\in\{1,3,5\}.
$$

**Theorem 2 (number in the whole interior).** Let the shape lie in D. There is no stationary point in the interior of the ellipsoid outside the disk Δ. Consequently:

- For y < 1 the stationary points in the whole interior are the centre, $N_y$ pairs on the short axis and $N_x$ pairs on the middle axis, and their number is $N=1+2N_y+2N_x\in\{1,3,5\}$.
- For y = 1 the stationary points in the whole interior are the centre and one circle in the equatorial plane if $b_p$ < z < $c_p$, and the centre alone otherwise.

For y < 1 the number is read from the map as follows. $N_y$ = 1 means that the shape lies between $\partial_1$ and $Z_1$, and $N_x$ = 1 that it lies between $\partial_2$ and $Z_2$. Where the two bands overlap the number is 5, in exactly one of them it is 3, and in neither it is 1.

![](p3en_fig1_count.pdf){width=76%}

**Figure 1.** The map of shapes and the number of stationary points. Horizontal: the short semi-axis y. Vertical: the long semi-axis z. The middle semi-axis is 1. Solid lines: thresholds at the centre ($Z_1$, $Z_2$). Dashed lines: thresholds at the poles ($\partial_1$, $\partial_2$). Squares: the thresholds of the spheroids. Star: the crossing point X. The curves are drawn through the centres of the certified strips of Paper II and are an illustration; the statements are those of the theorems. The numbers are those in the whole interior for shapes with three different axes.

| Region (Figure 1) | $A_y$ | $T_y$ | $A_x$ | $T_x$ | short-axis pairs | middle-axis pairs | N |
|:------------------------------------|:--:|:--:|:--:|:--:|:------:|:------:|:--:|
| lower right, containing the ball (1, 1) | + | + | + | + | 0 | 0 | 1 |
| touching the bottom edge between $c_o$ and $b_o$ | + | − | + | + | 1 | 0 | 3 |
| lower left | − | − | + | + | 0 | 0 | 1 |
| touching the right edge between $b_p$ and $c_p$ | + | − | + | − | 1 | 1 | 5 |
| touching the left edge between $\partial_2$ and $Z_2$ | − | − | + | − | 0 | 1 | 3 |
| touching the top edge | − | − | − | − | 0 | 0 | 1 |

**On the curves.** When the shape lies exactly on a curve, the pair on the axis belonging to that curve is not counted, because it has been absorbed at the centre or at the poles. On $Z_1$, for example, the number is 3 between X and $c_p$ and 1 between X and $c_o$. At the crossing point X both $A_y=0$ and $T_x=0$ hold, so neither pair is counted and only the centre remains. At the end points $c_o$ and $c_p$ there is also only the centre.

**The edges of spheroids.** On the edges the symmetry is higher and the count changes. The following concerns the whole interior.

- **Edge z = 1 (oblate).** The middle and longest axes are equal. For $c_o$ < y < $b_o$ there are 3 stationary points, the centre and one pair on the short axis; otherwise there is only the centre. The formula of Theorem 1 applies as it stands.
- **Edge y = 1 (prolate).** The short and middle axes are equal and the disk lies in the equatorial plane. For $b_p$ < z < $c_p$ there are the centre and **one stationary circle** in the equatorial plane; this follows from Proposition A and the rotational symmetry about the longest axis. The points are infinitely many, so the formula for the number is not used. Otherwise there is only the centre.
- **The ball.** Only the centre.

![](p3en_fig2_disk.pdf){width=100%}

**Figure 2.** Left: the position of the disk Δ. The four panels on the right: examples of the stationary points in the disk (points and circle). For the prolate spheroid there is a circle in place of the two pairs. The positions are floating-point illustrations and are not used in the proofs.

### What is added to the volume-preserving spheroids

The volume-preserving triaxial ellipsoids contain the volume-preserving spheroids, and these contain the ball:

$$
\Bigl\{\begin{gathered}\text{volume-preserving}\\[-2pt]\text{triaxial ellipsoids}\end{gathered}\Bigr\}\ \supset\ \Bigl\{\begin{gathered}\text{volume-preserving}\\[-2pt]\text{spheroids}\end{gathered}\Bigr\}\ \supset\ \{\text{ball}\}.
$$

When two axes become equal the ellipsoid is a spheroid, and when all three are equal it is a ball. At each step one degree of freedom of the shape is lost and the symmetry increases.

| | Triaxial | Spheroid | Ball |
|:----------------------|:-----------------|:---------------------------|:-----------------|
| equal axes | none | two | three |
| degrees of freedom of the shape | 2 | 1 | 0 |
| place in Figure 1 | the part y < 1 < z | bottom and right edges | corner (1, 1) |
| stationary points in the disk | 1, 3 or 5 | 1, 3, or centre and stationary circle | centre only |

On the map of shapes (Figure 1) the bottom edge (oblate) and the right edge (prolate) are the spheroids, and the two edges meet at the corner of the ball. Paper I treated these two edges. The present paper treats the whole, edges included. **What is added is the rest after the two edges are removed: the shapes whose three axes are all different.**

Since $E_K$ is invariant under similarities, the number of stationary points is the same whether the volume is held fixed or the semi-axes are written as (1, y, z). To give the body the volume of the unit ball, divide all three semi-axes by $(yz)^{1/3}$. Setting z = λ on the right edge and y = λ on the bottom edge recovers $K_\lambda$ of Paper I, up to the order of the coordinates. The four thresholds of Paper I all lie on the edges of D.

| | Contained: spheroids (two edges) | Added: three different axes (y < 1 < z) |
|:-----------------------------|:-------------------------------|:-------------------------------|
| where the number changes | four points $c_o$, $b_o$, $b_p$, $c_p$ | four curves $Z_1$, $Z_2$, $\partial_1$, $\partial_2$ |
| stationary points in the disk | 1, 3, or centre and stationary circle | 1, 3 or 5 |
| stationary circle | yes (prolate side) | no |
| shapes with a pair on the middle axis only | none | yes (the region with 3 on the left) |
| shapes with simultaneous events at the centre and the poles | none | exactly one (the crossing point X) |

The main point of the difference is that **the stationary circle comes apart into two pairs**. On a prolate spheroid the short and middle axes are equal, and for $b_p$ < z < $c_p$ the stationary points other than the centre form a circle in the equatorial plane (the saddle circle of Paper I). For each fixed z in this interval, a sufficiently small decrease of y from 1 breaks the symmetry; the circle disappears, and only one pair on the short axis and one pair on the middle axis remain, because $A_i$ > 0 and $T_i$ < 0 persist on both axes by continuity. Together with the centre this gives 5 points in the disk.

What happens after the circle has come apart depends on the long semi-axis z. For z = 3 the short-axis pair is absorbed at the centre and the middle-axis pair remains (Figure 3). At other heights the middle-axis pair may leave and enter through the poles. At the crossing point X the condition for the short-axis pair to enter the centre and the condition for the middle-axis pair to reach the poles hold at the same time, and only the centre remains in the interior.

![](p3en_fig3_split.pdf){width=98%}

**Figure 3.** How the stationary circle comes apart. The long semi-axis is fixed at 3 times the middle one, and the short semi-axis y decreases from 1. Top: the stationary points in the disk, drawn at constant volume. Round marks: the middle-axis pair. Square marks: the short-axis pair. Bottom: the positions of the pairs. The short-axis pair enters the centre at y ≈ 0.748. The positions are floating-point illustrations and are not used in the proofs. That the numbers are 5, 5 and 3 follows from Theorem 1.

**A pair that comes back.** Fix z at any value between 295/128 and 37/16 (from about 2.305 to 2.3125). Then the following table holds.

| y | $A_y$ | $T_y$ | $A_x$ | $T_x$ | short-axis pairs | middle-axis pairs | N |
|:------|:--:|:--:|:--:|:--:|:------:|:------:|:--:|
| 0.90 | + | − | + | − | 1 | 1 | 5 |
| 0.63 | − | − | + | − | 0 | 1 | 3 |
| 0.50 | − | − | + | + | 0 | 0 | 1 |
| 0.32 | − | − | + | − | 0 | 1 | 3 |

The signs are read from 16 boxes of the sign ledger mentioned at the end of Section 4, which is part of the bundle of Proposition A[^rows]. The numbers follow from Theorem 2. As y decreases, the middle-axis pair disappears and then appears again. Even when the shape is changed in one direction, the number of stationary points does not only decrease.

The reason lies in the form of the curve $\partial_2$ (Figure 4). In floating-point computation, as y decreases from 1, $\partial_2$ rises to a height z ≈ 2.330 at y ≈ 0.48 and then falls to z ≈ 2.276 at the left edge of D. A horizontal line slightly below the top therefore meets the curve twice.

What is proved is the following. For the last three shapes of the table the sign of $T_x$ is negative, positive and negative. Hence the horizontal line with z fixed meets $\partial_2$ at least once in 0.50 < y < 0.63 and at least once in 0.32 < y < 0.50. That there are exactly two intersections, and that the curve has a single top, is not proved.

[^rows]: Line numbers after decompression of `map.jsonl.gz`, counted from 1, in the order $A_y$, $T_y$, $A_x$, $T_x$. y = 0.90: 959, 4879, 3629, 6657. y = 0.63: 1620, 4650, 3551, 7649. y = 0.50: 1101, 4728, 3619, 6888. y = 0.32: 945, 4723, 3615, 7389.

![](p3en_fig4_return.pdf){width=80%}

**Figure 4.** The pair that comes back: an enlargement of Figure 1 near X. As in Figure 3, y decreases to the right (the reverse of Figure 1). Red line: z = 2.31. Marks: the four shapes of the table. The curves are floating-point illustrations and are not used in the proofs.

Seen in the other direction, the stationary circle of the spheroid is what appears when the symmetry returns. When the short and middle axes become equal, the whole circle obtained by rotating a stationary point on an axis about the longest axis consists of stationary points. The result for the contained family can be read as the boundary case of the general result.

The 3 points with a pair on the middle axis only are different from the 3 points of the oblate spheroid. The pair of the oblate spheroid lies on the short axis; this one lies on the middle axis. However thoroughly the two edges of spheroids are examined, this configuration does not appear there.

## 4 Proposition A: at most one pair on each axis

**Proposition A.** Let the shape lie in D. On the positive half 0 < r < 1 of each of the short and middle axes there is exactly one stationary point if $A_i$ > 0 and $T_i$ < 0, and none otherwise.

*Proof.* On axis i put $e(r)=E(r\,e_i)$, $\sigma=r^2$ and $H(\sigma)=e'(r)/r$. The derivatives in the other two directions vanish by mirror symmetry, so the stationary points on the axis with 0 < r < 1 are the zeros of H for 0 < σ < 1. H is continuous up to both ends (at the pole, $k\le|\xi-q|$ bounds the r-derivative of the integrand of e uniformly, and dominated convergence applies), with H(0) = $A_i$ and H(1) = $T_i$.

The range of shapes and σ is divided into finitely many closed boxes, and on each box one of the following three is proved by interval arithmetic.

1. H does not vanish.
2. $e''<0$.
3. $dH/d\sigma<0$.

On boxes touching the pole, rules 2 and 3 are statements about the part r < 1.

Since $e''=H+2\sigma\,dH/d\sigma$, at a zero of H with 0 < σ < 1 both rule 2 and rule 3 give dH/dσ < 0. A box with rule 1 contains no zero. Hence every zero of H is a downward crossing from positive to negative. Between two downward crossings there would have to be an upward one. There is none, so H has at most one zero.

Next we look at the signs at the two ends.

*Near the centre.* If $A_i<0$, H is negative immediately next to the centre. The same holds if $A_i=0$. In that case $H(0)=e''(0)=0$, so neither rule 1 nor rule 2 can hold on a box containing σ = 0. The remaining rule 3 gives

$$
H(\sigma)=\int_0^{\sigma}\frac{dH}{d\tau}\,d\tau<0
$$

for σ > 0 in that box. So H is negative immediately next to the centre.

*Near the pole.* If $T_i>0$, H is positive immediately before the pole. The same holds if $T_i=0$. In that case $\lim_{r\uparrow1}e'(r)=H(1)=0$, so rule 1 cannot hold on a box containing σ = 1, and rule 2 or rule 3 holds. With rule 2 the function $e'$, and with rule 3 the function H, decreases strictly to 0. Hence, for r < 1 in that box,

$$
e'(r)>\lim_{\rho\uparrow1}e'(\rho)=0\quad\text{or}\quad H(\sigma)>\lim_{\tau\uparrow1}H(\tau)=0,
$$

and in either case H is positive immediately before the pole. Only the decrease for r < 1 and the limit at r = 1 are used, not differentiability at the pole.

If $A_i>0$ and $T_i<0$, there is a zero by the intermediate value theorem, and it is unique by the argument above. If $A_i\le0$, H is negative next to the centre. If there were a zero, H would be negative to the left of the first zero, which contradicts the fact that every zero is a crossing from positive to negative. If $T_i\ge0$, H is positive before the pole. If there were a zero, H would be positive to the right of the last zero, which gives the same contradiction. So in both cases there is no zero. ∎

The signs of $A_i$ and $T_i$ for each shape are read from Theorem 1 of Paper II and the sign ledger. Wherever both computations decided a sign, they agreed.

## 5 Proposition P: nothing in the disk off the axes

**Proposition P.** Let the shape lie in D with y < 1. A point of the disk Δ with $q_xq_y$ ≠ 0 is not stationary.

*Proof.* Rotate the point q and the integration variable ξ together by a small angle in the xy plane. The factor k and the measure on the sphere do not change; only g changes. Differentiation gives

$$
q_y\,\partial_{q_x}E-q_x\,\partial_{q_y}E=\Bigl(\frac1y-y\Bigr)\,\bigl\langle k\,G(g)\,(u_xu_y-n_xn_y)\bigr\rangle,\qquad G(g)=-g f'(g).
$$

Write R(q) for the mean on the right. R is odd in $q_x$ and odd in $q_y$. Inside the ball |ξ − q| has a positive lower bound and f extends analytically to g = 1, so R is smooth. Hence

$$
C(q;y,z)=\frac{\langle k\,G(g)\,(u_xu_y-n_xn_y)\rangle}{q_x\,q_y}
$$

can be written with the mixed derivative as

$$
C(q;y,z)=\int_0^1\!\!\int_0^1(\partial_{q_x}\partial_{q_y}R)(a\,q_x,\,b\,q_y)\,da\,db
$$

and extends continuously to the axes and the centre. On the rim of the disk its value is defined as the limit from inside. With $(q_x,q_y)=(r\cos\beta,\,r\sin\beta)$,

$$
C=\frac{2\,R}{r^2\sin2\beta}.
$$

If q and ξ are rotated together so that the direction of q is fixed, the integrand of R and its derivative in β are bounded uniformly for r < 1, because k ≤ |ξ − q|. By dominated convergence R and $\partial_\beta R$ have limits as r → 1. The limit of C is determined off the axes by the quotient above, and on the axes, where R vanishes, by $\partial_\beta R$. The values on the rim are used only to decide the sign on a closed range; the conclusion of Proposition P concerns r < 1.

At a stationary point the left-hand side is zero. If y < 1, then 1/y − y > 0, so a stationary point with $q_xq_y$ ≠ 0 would need C = 0. But **C > 0** for all shapes in D and on the whole closed disk (computation of Section 7). ∎

Because the factor 1/y − y has been taken out, the sign of C can be verified in the same way for shapes close to y = 1. On the prolate edge C is also positive, but the factor vanishes there and Proposition P makes no statement. This is consistent with the existence of the stationary circle.

**Proof of Theorem 1.** In the disk $\partial_{q_z}E$ = 0. By Proposition P the stationary points lie on the two axes only, and Proposition A gives their number. The centre is always stationary, and the two axes meet only at the centre. ∎

**Corollary 3 (oblate spheroids and the ball).** For shapes on the edge z = 1 (5/16 ≤ y ≤ 1) the number of stationary points in the whole interior is 3 if $c_o$ < y < $b_o$, and otherwise 1, the centre alone. The points of the pair on the short axis are saddles of index 1.

*Proof.* For z = 1 and y < 1 the shape is invariant under rotations about the short axis. The disk Δ contains the short axis, so every interior point can be moved into Δ by such a rotation. On Δ we have $\partial_{q_z}E=0$, so Theorem 1 gives the number on Δ. On this edge $A_x>0$ and $T_x>0$, so $N_x=0$, and all stationary points on Δ lie on the short axis, which is the axis of rotation. Rotating back therefore adds no points, and this is the number in the whole interior. At the points of the pair on the short axis, the second derivative along the axis is negative by Section 4. The second derivatives in the two directions perpendicular to the axis are equal by symmetry and positive by the identity of Section 5 (see the proof of Corollary 4 in Section 6). For the ball every point can be rotated onto one axis, and Proposition A leaves only the centre. ∎

This corollary uses neither Proposition I nor the computational assertions C1 to C6 of Paper I. On the oblate side, within this range, it confirms the result of Paper I by a different route.

## 6 Proposition I: nothing outside the disk

**Proposition I.** Let the shape lie in D. An interior point with $q_z$ ≠ 0 is not stationary.

*Proof.* Since E is even in $q_z$, the function

$$
W(q;y,z)=\frac{\partial_{q_z}E(q)}{q_z}
$$

can be written inside the ball as $W=\int_0^1(\partial_{q_z}^2E)(q_x,q_y,a\,q_z)\,da$ and extends continuously to $q_z$ = 0. In particular $W=\partial_{q_z}^2E$ on the disk. On the sphere its value is defined as the limit from inside. We show in two cases that the limit exists.

*On the sphere with $q_z\ne0$ (including the ends of the longest axis).* From k ≤ |ξ − q| and |Lv| ≥ y|ξ − q|, the integrand of $\partial_{q_z}E$ given below is uniformly bounded. It converges except at the single contact point ξ = q, so $\partial_{q_z}E$ has a limit by dominated convergence, and the limit of W is given by the quotient.

*Near the equator of the sphere.* Put

$$
q_z=\tanh\alpha,\qquad (q_x,q_y)=\kappa\,\mathrm{sech}\,\alpha\,(\cos\beta,\sin\beta),
$$

and change the integration variable to ζ by

$$
\xi=\frac{(\zeta_x,\ \zeta_y,\ \zeta_z\cosh\alpha+\sinh\alpha)}{\cosh\alpha+\zeta_z\sinh\alpha},\qquad \zeta\in S^2 .
$$

Write $J(\alpha,\kappa,\beta)=\partial_{q_z}E(q)$ in these coordinates. For κ = 1 the contact point stays at ζ = (cos β, sin β, 0) for every α. Away from this single point the integrand differentiated in α converges, and the bounds given in Section 2 of the assembly document of Theorem 2 and the documents cited there allow dominated convergence. Hence $\partial_\alpha J$ extends continuously to κ = 1 near α = 0. Since J(0, κ, β) = 0,

$$
W=\frac{\alpha}{\tanh\alpha}\int_0^1(\partial_\alpha J)(a\alpha,\kappa,\beta)\,da .
$$

So W extends continuously to α = 0 with the value $\partial_\alpha J(0,\kappa,\beta)$, κ = 1 included.

For W defined in this way, **W > 0** on the whole closed ball and for all shapes in D (computation below and Section 7). Hence $\partial_{q_z}E\ne0$ at every interior point with $q_z$ ≠ 0. ∎

The meaning is simple. As one moves away from the disk in the direction of the longest axis, the energy keeps increasing.

The formula behind W is

$$
\partial_{q_z}E=\Bigl\langle \xi_z\bigl(G(g)-f(g)\bigr)-\frac{k\,z\,u_z}{|Lv|}\,G(g)\Bigr\rangle .
$$

W contains no factor that vanishes at y = 1 or z = 1. Therefore **the same computation applies on the edges of spheroids as it stands**.

**Proof of Theorem 2.** By Proposition I all interior stationary points lie on the disk Δ. For y < 1 Theorem 1 gives their number. For y = 1 every point of the disk can be moved onto one axis by a rotation about the longest axis, so Proposition A leaves only the centre and, for $b_p$ < z < $c_p$, one circle. ∎

**What this gives on the edges.** On the edge y = 1 the disk lies in the equatorial plane of the prolate spheroid, and Proposition I says that there are stationary points only in the equatorial plane. For z ≤ 6 this confirms by a different route what Paper I treated as the problem of the meridian section. The classification of Paper I is conditional on six computational assertions (C1 to C6); the present route does not use them. The oblate edge z = 1 is also settled by Corollary 3, which does not use Proposition I.

**Result of the computation.**

| Item | Value |
|:--------------------------------------------------|:-------------------|
| initial boxes to be decided (32 of shape × 1,770 of position) | 56,640 |
| initial boxes with W > 0 established | 56,640 |
| initial boxes left undecided | 0 |
| boxes with W < 0 | 0 |
| all boxes, including those later subdivided | 60,300 |
| of these, final boxes | 58,470 |
| greatest depth of subdivision | 11 |
| computing time (CPU) | 52.0 hours |

### Corollary: types of the stationary points

The signs established for the count also determine the types of the stationary points. No new computation is needed.

The index of a stationary point is the number of negative eigenvalues of the Hessian there. Since p = Lq is an invertible linear change of variables, the index is the same whether it is counted in p or in q.

**Corollary 4.** Let the shape lie in D. In (a) and (b) let y < 1. A "pair" means stationary points on a coordinate axis other than the centre.

(a) Within the disk, the points of the short-axis pair are saddles and those of the middle-axis pair are local maxima; all are non-degenerate.

(b) Within the ellipsoid, the points of the short-axis pair are saddles of index 1 and those of the middle-axis pair are saddles of index 2.

(c) The index of the centre is 0 (a strict local minimum) if $A_y$ > 0, 1 if $A_y$ < 0 < $A_x$, and 2 if $A_x$ < 0. The centre is degenerate only when the shape lies on $Z_1$ or $Z_2$, and it is then a degenerate saddle. In all cases, degenerate ones included, the index of the centre is the number of negative values among $A_x$ and $A_y$, and the dimension of the kernel is the number of zeros among them. In particular the centre at $c_p$ is a degenerate saddle of index 0 with a two-dimensional kernel: a degenerate point of index 0 need not be a local minimum. Hence only the centre can be a local minimum, and it is one only if $A_y$ > 0.

(d) For y = 1 and $b_p$ < z < $c_p$ the stationary circle in the equatorial plane is non-degenerate in the two directions perpendicular to the circle, with index 1 there. Only the direction along the circle is degenerate (Morse–Bott type).

*Proof.* First let y < 1. At a point on a coordinate axis the Hessian is diagonal by mirror symmetry. Dividing the identity of Section 5 by $q_xq_y$ gives

$$
\frac{\partial_{q_x}E}{q_x}-\frac{\partial_{q_y}E}{q_y}=\Bigl(\frac1y-y\Bigr)C>0 .
$$

At a stationary point on the short axis $\partial_{q_y}E=0$, and letting $q_x\to0$ gives $\partial_{q_x}^2E>0$. At a stationary point on the middle axis $\partial_{q_x}E=0$, and letting $q_y\to0$ gives $\partial_{q_y}^2E<0$. The second derivative along the axis is $e''=2\sigma\,dH/d\sigma<0$ by Section 4. This proves (a). For (b), add that $\partial_{q_z}^2E=W>0$ on the disk.

Next we prove (c). The Hessian at the centre is diagonal with entries $A_x$, $A_y$ and W(0) > 0. Letting the point tend to the centre in the identity above gives $A_x-A_y=(1/y-y)\,C(0)\ge0$, with equality only for y = 1. Hence $A_x$ < 0 < $A_y$ is impossible, and the index takes only the three values stated. For y = 1 we have $A_x=A_y$, so the index is 0 or 2, and at $c_p$ the kernel is two-dimensional. If $A_i=0$, then H < 0 immediately next to the centre, as shown in Section 4, that is, $e'(r)<0$. E decreases when one leaves the centre along axis i, and it increases along the longest axis because W(0) > 0. So the centre is neither a local minimum nor a local maximum.

Finally, in (d) the second derivative in the radial direction is negative by Section 4, that in the direction of the longest axis is positive because W > 0, and that along the circle is zero by rotational symmetry. ∎

| | middle axis | short axis | longest axis | index |
|:-----------------|:--:|:--:|:--:|:--:|
| short-axis pair | + | − | + | 1 |
| middle-axis pair | − | − | + | 2 |

The circle of Corollary 4(d) is the saddle circle of Paper I. When y decreases slightly from 1 and the circle comes apart, two saddles of index 1 and two saddles of index 2 remain. In the angular direction the short-axis pair gives local minima and the middle-axis pair gives local maxima.

## 7 Computation and verification

**Common form.** Every computation encloses the value of a quantity in an interval and reads only its sign (GeoEnclosure [3]). The code, the ledgers and the checkers were written specifically for the three propositions. The plan and the code are fixed in a commit and audited, and each bundle is then run once only. The results are kept in ledgers and re-read by a separately written checker. The treatment of numbers differs among the three computations. Proposition A uses interval arithmetic in MPFR [11] and Proposition P interval arithmetic in Arb [4]. For Proposition I, which needs many points, the integrals at the points are computed in double-precision floating-point arithmetic, and the rounding and quadrature errors are controlled by separately proved upper bounds.

**Proposition A.** The range of shapes was divided into 4 × 8 parts and the radius into 16, which for the two axes gives 1,024 initial boxes.

**Propositions P and I.** Enclosing the integral directly over a box widens the interval by the width of the box and requires too many subdivisions. The integral is therefore controlled with a small error at points only, and Chebyshev polynomials connect the points. The interpolation error is bounded from the width of the complex region to which the quantity extends. Just inside the sphere this width shrinks to zero; there, and only there, the range is divided into thin layers connected by bounds on derivatives. Finally the sign of the polynomial minus the error bound is decided on each box.

For Proposition I, 32 initial boxes of shape together with two coordinate charts of position, one for the side of the central section and one for the ends of the longest axis, and with the layers next to the sphere, cover all shapes and positions without a gap. On each of the 58,470 final boxes the lower bound of the polynomial, including rounding and omitted terms, exceeds 1/16. The remaining errors of interpolation and point values add up to at most 3/64, so W > 0 on every box. The number 1/16 is the threshold imposed on the lower bound of the polynomial; it is not claimed as a lower bound of W itself.

| | Proposition A | Proposition P | Proposition I |
|:-------------------------------|---------------:|---------------:|---------------:|
| sign to be proved | three rules | C > 0 | W > 0 |
| variables (2 of shape + position) | 3 | 4 | 5 |
| points used for interpolation | 110,970 (near the centre only) | 286,929 | 20,732,885 |
| initial boxes | 1,024 | 1,920 | 56,640 |
| undecided boxes | 0 | 0 | 0 |
| CPU time (hours) | 5.54 | 31.49 | 52.0 |

**Audit.** For Proposition A all decisions in the ledger were repeated with separate code, and 18,336 points inside the boxes were computed by a different quadrature; no value fell outside the proved intervals. For Proposition P all 286,929 computed points were compared with a different quadrature (difference at most $1.7\times10^{-8}$), and the lower bounds of the 20,868 accepted boxes were recomputed with a different enclosure. For Proposition I all points were computed twice on the research computer and agreed. In the audit, all steps after the point values (the coefficients of the polynomials, the restrictions to each shape and the decisions on the 56,640 initial boxes) were repeated on a different machine and agreed with the record byte for byte. One point was chosen at random from each of the 10,508 sets of points and compared with a different quadrature; the largest difference was $3.1\times10^{-7}$, within the permitted error $1/51200$. In addition, W was computed directly by a different quadrature at 720 points inside the boxes, and no value fell outside the range proved for its box. The different quadratures are floating-point computations and carry no guarantee.

**An error that was corrected.** The first full computation for Proposition P contained an error. The lower end of an interval containing zero was squared as it stood, and small pieces were accepted that should not have been certified. The error passed both the audit of the bundle and the audit of the result, and was found only after the result had been adopted, during the preparation of Proposition I. The adoption was then withdrawn, the code was corrected and all points were recomputed. This paper uses only the corrected result. The code before the correction (commit `1ff8188`) and its result (commit `31d73ca`) remain public.

## 8 Relation to earlier work

To the author's knowledge no earlier work counts the stationary points of the angle energy on triaxial ellipsoids. The search was limited, and this is not a claim that no such work exists.

**Cases with a single stationary point.** For some quantities that depend on an interior point of a convex body only through the distances to the boundary in the various directions, it is known that there is only one stationary point. Liu, Peng and Zhong [5] prove this for one such quantity on bounded convex domains. O'Hara [6] defined centres given by powers of the radial distance for general exponents, and for some exponents uniqueness is known for convex bodies (Sakata [7] and the references there). The angle energy uses the direction of the normal as well as the distance and does not fall under these theorems. On the ellipsoid, the simplest of convex bodies, its number of stationary points varies among 1, 3 and 5.

**A classical case where a number depends on the position of a point.** The number of normals to an ellipsoid through a given point is, in general position, 2, 4 or 6, depending on where the point lies (Aliyev [8] and the references there). What is counted is different, but the number is likewise decided by the side of two surfaces on which one lies, which resembles the two bands of the present paper.

**Computations that settle a number over a whole range.** Figueras, Tucker and Zgliczyński [9] counted the relative equilibria of the restricted four-body problem by interval arithmetic over the whole range of masses. The aim is close to that of the present paper. The numbers themselves had been obtained earlier by Barros and Leandro [10].

## 9 Scope and open problems

**What is proved.** For every shape in D the number of stationary points in the whole interior of the ellipsoid has been determined, on the curves and the edges included. The types of the stationary points have been determined as well.

**What is not proved.**

- *Outside D.* Nothing is said for y < 5/16 or z > 6. Wherever this paper says "whole" or "all", it means within D.
- *The finer form of the degenerate centre.* When the shape lies exactly on $Z_1$ or $Z_2$, the centre is a degenerate saddle. Its higher-order normal form has not been studied.
- *The exact number of intersections with $\partial_2$.* What Section 3 proves about the pair that comes back is the number of stationary points at four values of y and the existence of at least two intersections.
- *Points on the surface.* Only interior stationary points are counted.
- *The smallest value.* C > 0 is proved, but the minimum of C has not been determined.

**Assumptions and weak points.** The proofs rest on the correctness of the interval arithmetic, on the derivation of the formulas and error bounds, on the proof of the rounding error bounds for the double-precision computation of Proposition I, on the code that encloses the integrals, and on the checkers. The audit compared the results with different quadratures, but the whole was not reproduced with separately written interval arithmetic. There has been no external review yet. Theorem 1 of Paper II is also used.

**Next problems.**

1. Study the gradient flow: from which starting points is each stationary point reached? This is the subject of the next paper.
2. Follow the four curves outside D. If the longest semi-axis is scaled to 1 and the shape is taken to extremes, the ellipsoid approaches a needle (dimension 1) or a plate (dimension 2). In the family of spheroids the needle and the plate are at opposite ends with the ball (dimension 3) between them. In the triaxial family there are paths from the needle to the plate that do not pass through the ball. What happens to the stationary points near these two ends is outside the range of this paper.
3. Find out whether other quantities built from the angle and the normal give the same map.

## Process and AI disclosure

This work was carried out by one human author together with several AI systems, under a division of roles. The author set the questions, approved the plans, decided on the adoption of the results, and is responsible for the content. The products used and their roles were as follows.

- **Design** (Claude Code, Claude Opus 5.6, Anthropic): design of the proofs and derivation of the error bounds.
- **Implementation** (ChatGPT Codex, GPT-6.3 Astra, OpenAI): code, ledgers and checkers; the assembly documents of Theorems 1 and 2; independent verification of the designs made by other roles.
- **Execution** (ChatGPT, GPT-6.2, OpenAI): running the approved computations on the research computer.
- **Audit** (Claude, Claude Opus 5.6, Anthropic): audit of the derivations, the code and the results; comparison with different quadratures; drafting of this manuscript.
- **Literature** (Perplexity): search for earlier work. The works found were checked by the auditing role against the originals or the bibliographic registries.

The auditing role also drafted the manuscript, so the audit is not independent of the manuscript. The drafts were read by ChatGPT Codex (implementation), by Claude Code (design), and by Gemini Neon (Google) and Muse (Meta), which took no part in the computations; their comments have been incorporated. The classification of types in Corollary 4 goes back to a comment by the implementing role. This was not an external review.

No AI system is an author. The author checked the complete Japanese manuscript and approved its publication on 28 December 2026. The auditing role translated this English version from the approved Japanese text.

\needspace{25\baselineskip}

## Data and code availability

The bundles of the computations, the registered results, the audit records and the assembly documents are public in fixed versions at the following commits. Repository: <https://github.com/cotaxxxx/bg-triaxial-family>

| Item | Commit |
|:-------------------------------------|:---------------------------------------------|
| Bundle of Proposition A | `197bd7d34b270e788cf435500c47fe96e0112f7d` |
| Assembly of Proposition A (equality at the ends, signs in the six regions) | `2f0246034374762ecd53001f353c6d2cd5135745` |
| Result of Proposition A (in two parts) | `4c4d976f9a8170ca8168641178062bce252961f5` |
| Audit of the result of Proposition A | `27d8429d2673993bb045023bf9c59ca5fc0ed12d` |
| Bundle of Proposition P (corrected) | `bf5465bda92531783d5f5198f34f207bd854845b` |
| Withdrawn earlier result of Proposition P (not used in the proof) | `31d73ca848c802a96124757c9cf2ff2c6ec8ce74` |
| Result of Proposition P | `fc953e818ba76d7f4428fc5301209f77964109b2` |
| Audit of the result of Proposition P | `840cc0d98eef707f7b84cf3c063ca4cba5969500` |
| Assembly of Theorem 1 | `1e6a6fae8b4a76c3a1854bb13392cef487c3e6e5` |
| Review of the bounds for Proposition I (Lemma L holds; a gap in the coordinates is pointed out) | `8c4bad61b1b700c0abb6f95114ced9c95fd66875` |
| Ruling on that gap | `7270575532ed87a0707ee7c754b90ae184a5de69` |
| Bundle of Proposition I | `ce852635fb59a682ed1743e46c9300e8e4318124` |
| Result of Proposition I | `d582c638bf84647483cbf5af434dfdfa85c01385` |
| Audit of the result of Proposition I | `fff73bac81d9d233d47646fdd75097c0d1af1b07` |
| Assembly of Theorem 2 | `e875bb7911f446f1b4be958db47569c25cf51608` |

The Zenodo record of this paper (doi:10.5281/zenodo.25695235) also contains a reproduction archive with the bundles, the assembly documents, the audit records and the figure scripts, and the original result files of the three computations.

The assembly documents write the axis ratio as 1 : s : st and number the short, middle and longest axes 1, 2 and 3. They correspond to (y, z) of this paper by y = 1/s and z = t. The quantities C and W are called $C_{12}$ and $W_3$ there.

## References

[1] K. Furuta, *Saddle pairs, a saddle circle, and nothing else: stationary points of an angle energy across all spheroid shapes*, Version v1.0, Zenodo, 2026. doi:10.5281/zenodo.24495446

[2] K. Furuta, *A Map of the Angle Energy on Triaxial Ellipsoids: Four Threshold Curves of Stationary Points, with Reproduction Code and an Interactive Viewer*, Version 1.0, Zenodo, 2026. doi:10.5281/zenodo.24581453

[3] K. Furuta, *GeoEnclosure: A Methodology of Interval Enclosure and Sign Determination Based on Problem Structure*, Version 1.0, Zenodo, 2026. doi:10.5281/zenodo.24421364

[4] F. Johansson, Arb: Efficient Arbitrary-Precision Midpoint-Radius Interval Arithmetic, *IEEE Trans. Comput.* 66 (2017), 1281–1292. doi:10.1109/TC.2017.2690633

[5] J. Liu, S. Peng, F. Zhong, On the uniqueness of the critical point of $\psi_\Omega$, arXiv:2603.25096, 2026.

[6] J. O'Hara, Renormalization of potentials and generalized centers, *Adv. Appl. Math.* 48 (2012), 365–392. doi:10.1016/j.aam.2011.09.003, arXiv:1008.2731.

[7] S. Sakata, Stationary radial centers and characterization of convex polyhedrons, arXiv:1603.08324, 2016.

[8] Y. N. Aliyev, Apollonius Problem and Caustics of an Ellipsoid, *Int. Electron. J. Geom.* 17 (2024), 402–420. doi:10.36890/iejg.1368456

[9] J.-L. Figueras, W. Tucker, P. Zgliczyński, The Number of Relative Equilibria in the PCR4BP, *J. Dyn. Differ. Equ.* 36 (2024), 2827–2877. doi:10.1007/s10884-022-10230-6

[10] J. F. Barros, E. S. G. Leandro, Bifurcations and Enumeration of Classes of Relative Equilibria in the Planar Restricted Four-Body Problem, *SIAM J. Math. Anal.* 46 (2014), 1185–1203. doi:10.1137/130911342

[11] The GNU MPFR Library, version 4.2.2. <https://www.mpfr.org>

## Appendix. Title and abstract in Japanese

\begingroup\jafont\XeTeXlinebreaklocale "ja"\XeTeXlinebreakskip=0pt plus 1pt

**1個、3個、5個、そして外にはなにもない**

**三軸楕円体の角度エネルギーの停留点を数える**

凸体とその内部の一点に対して、その点から境界の点を見る向きと、そこでの外向き法線とがなす角（動径–法線角）の二乗を、錐体積に関して平均したものを角度エネルギーと呼ぶ。この連作の論文 I は、体積保存回転楕円体族での停留点を分類し、論文 II は三本の軸がすべて違う楕円体について、停留点が出入りする境目を形の地図の上の四本の曲線として決めた。地図の各領域にいくつの停留点があるかは、論文 II では決めなかった。本論文は、楕円体の内部全体での個数を決める。

半軸を y ≤ 1 ≤ z と書く。本論文が扱う形は、長方形 D = [5/16, 1] × [1, 6] の中だけである。以下の主張は、すべてこの範囲についてのものである。楕円体の内部の停留点はすべて、最長軸に垂直で中心を通る切り口の円板の上にある。y < 1 では、停留点は中心と、短軸の上の高々一対と、中間軸の上の高々一対に限られ、総数は 1 個、3 個、5 個のどれかである。どの形で何個になるかは、四本の曲線の地図からそのまま読める。y = 1 では、$b_p$ ≈ 2.065 と $c_p$ ≈ 4.724 の間の z で中心と赤道の停留円一つ、それ以外では中心だけである。体積保存三軸楕円体族は、論文 I の体積保存回転楕円体族を含む。その差分、つまり三本の軸がすべて違う形では、扁長回転楕円体にあった停留円が二つの対にほどけ、回転楕円体にはない 5 個の形と、中間軸の上だけに対をもつ形が現れる。個数の変わり方は一方通行ではない。長い半軸を z = 2.31 に固定して短い半軸を縮めていくと、5 個、3 個、1 個、3 個となる形が順に現れ、一度消えた対が戻ってくる。

証明は計算機を使う。候補の点を一つずつ追わず、一つの量の符号を示して、広い場所の候補をまとめて消すところに特徴がある。停留点の型も、同じ符号から系として読める。

\endgroup
