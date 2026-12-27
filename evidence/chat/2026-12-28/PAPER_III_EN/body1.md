---
title: "One, Three, Five, and Nothing Outside: Stationary Points of an Angle Energy on Triaxial Ellipsoids"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "Version 1.0 · 28 December 2026 · DOIPLACEHOLDER"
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
