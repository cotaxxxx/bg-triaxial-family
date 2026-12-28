---
title: "What Stays and What Leaves: How Angle Energy Determines the Fate of Points in Triaxial Ellipsoids"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "Version 1.0 · 29 December 2026 · doi:10.5281/zenodo.25728481"
---

## Abstract

From a point inside a convex body, look around at the surface and square the angle between the line of sight and the surface normal. The mean of this square, weighted by the volume of the thin cones that spread from the point to the surface, is called the angle energy. Paper III of this series determined where the stationary points of this quantity lie, and how many there are, for ellipsoids whose three axes may have different lengths. All of them lie on the disk cut out by the plane through the centre perpendicular to the longest axis. The present paper asks what comes next. Starting from a point of the disk and always moving in the direction in which the angle energy decreases fastest, where does one arrive?

We write the three semi-axes in increasing order as y ≤ 1 ≤ z and treat only the shapes in the rectangle D = [5/16, 1] × [1, 6]. When the three lengths are all different, almost every point of the disk has one of only two fates: it approaches the centre, or it reaches the rim and leaves. The only exceptions are the stationary points themselves and a few curves that approach saddles. The form of the set that goes to the centre changes across the four curves of Paper II; it is the whole disk, a band, the inside of a closed ring, a segment on the middle axis, or the centre alone. A ring occurs only for the shapes with five stationary points, that is, when both the short axis and the middle axis carry a pair of stationary points other than the centre. Then four flow lines that join maxima and saddles alternately form the ring, and only its inside goes to the centre. When the short axis carries its pair but the middle axis does not, the ring does not close, and the dividing line consists of two curves that extend to the rim. A point off the disk either reaches the surface or approaches the disk without limit and converges to a single point.

The proof rests on two things. One is a monotone quantity that orders the flow between the axes; it comes from a positivity result of Paper III. The other is a lemma stating that the pattern of inflow and outflow along the rim is decided by two signs at the ends of the axes. The lemma is proved with computer assistance, by interval computations at 8,512 points and interpolation.

## 1 Introduction

**So far.** Paper I [1] classified the stationary points on spheroids. Paper II [2] moved on to triaxial ellipsoids and showed that the shapes at which stationary points enter or leave form four curves. Paper III [3] determined the number, the position and the type of the stationary points in each of the regions separated by these curves. For y < 1 the number is 1, 3 or 5; for y = 1 there is in addition the case in which the stationary points are the centre and a whole circle.

In terms of landscape, the stationary points are valley floors, passes and summits. Their positions and kinds are known. But the list of stationary points alone does not tell into which valley the rain runs from a given place.

**The question.** Start from a point of the disk and move in the direction in which the angle energy decreases. **Which points stay with the centre, and which leave through the rim? What is the shape of the line that divides the two?** This is the question of the paper.

**The answer.** Every shape with y < 1, including the shapes on the curves, belongs to one of the following six types. We name them by the set that goes to the centre. The labels are the same in Figure 1, in Figure 2 and in the table of Theorem 1.

- (a) **The whole disk** goes to the centre.
- (b) A **band** between two lines goes to the centre.
- (c) **The inside of a closed ring** goes to the centre.
- (d1) Only **the segment of the middle axis between the two maxima** goes to the centre.
- (d2) Only **the whole middle axis** goes to the centre.
- (e) **The centre alone** remains; everything else leaves.

For y = 1 there is in addition a type in which the stationary points are the centre and a whole circle (Theorem 2).

![](p4en_fig1_flows.pdf){width=100%}

**Figure 1.** Six flows on the disk. The middle axis is horizontal, the short axis vertical. Arrows show the direction in which the angle energy decreases. Blue: goes to the centre. Pale orange: leaves through the rim. The red line is the border between them, called the divide in the text. A cross is a saddle and a triangle a maximum within the disk; for some shapes the centre itself is one of these. In (d1) and (d2) only the points on the red line go to the centre. The difference lies at the ends of the line: in (d1) it ends at the two maxima (which do not move themselves), in (d2) it continues to the rim. The pictures come from floating-point computation and are not used in the proof.

**Conventions of language.** A "point" is a place inside the ellipsoid; it has neither size nor mass. "Flow" is a mathematical word for the family of curves that follow the direction of decrease of the energy. "Time" is the scale along these curves, not a time in which an object moves. "Approaches" and "goes to" mean convergence in the limit as time increases without bound. Maxima and saddles are meant within the disk. By Corollary 4 of Paper III, in the whole interior one uphill direction is added along the longest axis, so that the maxima, too, become saddles.

**Limits.** Only shapes in D are treated. The flow ends when it reaches the surface. The detailed classification concerns the flow on the disk; off the disk we prove only Proposition 3 of Section 7.

## 2 The flow

**Shapes and coordinates.** As in Paper III, the semi-axes (1, y, z) are taken along the x, y and z axes; x is the middle axis, y the short axis and z the longest axis. Put L = diag(1, y, z) and p = Lq, with q in the unit ball. The range of shapes is

$$
D=[5/16,\,1]\times[1,\,6]\ni(y,z).
$$

For a point ξ of the unit sphere put

$$
v=\xi-q,\quad k=1-q\cdot\xi,\quad u=\frac{Lv}{|Lv|},\quad n=\frac{L^{-1}\xi}{|L^{-1}\xi|},\quad g=u\cdot n,\quad f(g)=\arccos^2 g .
$$

Then the angle energy is E(q) = ⟨k f(g)⟩, where ⟨·⟩ is the mean over the unit sphere. The disk is Δ = {$q_z$ = 0, |q| < 1} and the rim is the circle $q_z$ = 0, |q| = 1. In the ellipsoid itself the disk is an ellipse with semi-axes 1 and y.

**The flow.** Directions are measured with the lengths of the ellipsoid itself. That is, we put $E_K(p)=E(L^{-1}p)$ and move the point p by $dp/dt=-\nabla_pE_K$. In terms of q this reads

$$
\frac{dq_i}{dt}=-\frac{1}{\ell_i^2}\,\frac{\partial E}{\partial q_i},\qquad (\ell_x,\ell_y,\ell_z)=(1,y,z).
\tag{1}
$$

We use the lengths of the ellipsoid because the question is about points in the ellipsoid. The direction of steepest descent depends on how length is measured. With the lengths of the coordinates of the ball, one would choose the steepest direction after each axis has been rescaled, and in the original ellipsoid this is no longer the steepest one. The divisor $\ell_i^2$ corrects this difference. Another way of measuring would change the form of the flow lines, but not the positions or the types of the stationary points.

**The gradient.** Put $G=-g f'(g)$ and $\Phi=G-f$. Then each of the three components is

$$
\frac{\partial E}{\partial q_i}=\Bigl\langle \xi_i\,\Phi(g)-\frac{k\,\ell_i u_i}{|Lv|}\,G(g)\Bigr\rangle .
\tag{2}
$$

Paper III used this formula only for the component along the longest axis. The other components take the same form, as one sees by differentiating $g=k/(|Lv|\,|L^{-1}\xi|)$.

**Smoothness.** Since k ≥ 0, the formula above gives 0 ≤ g ≤ 1. The function f extends smoothly through g = 1 and is singular only at g = −1, so f, G, Φ and their derivatives are bounded. Moreover k ≤ |v| and |Lv| ≥ y|v|; hence the integrand in (2) is bounded, and its first derivatives are bounded by a constant times (1 + 1/|v|). The mean of 1/|v| over the sphere is 1. The gradient is therefore smooth in the interior of the ball, extends continuously to the surface, and is Lipschitz continuous on the closed ball. If q and ξ are rotated together, k and |v| do not change; so, away from the centre, the derivatives with respect to the angle extend continuously to the surface as well, up to second order.

Five consequences follow, all of which are used later. The first two serve in the treatment of the rim and the axes (Sections 5 and 6), the other three in narrowing down the destinations (Sections 5 to 7).

- A point where the gradient is zero is never reached in finite time.
- By reflection symmetry, on an axis the component of the gradient perpendicular to that axis is zero. Hence $|\partial E/\partial q_i|$ is bounded by a constant times $|q_i|$, and a solution off the axes does not reach an axis in finite time; nor does it reach the end of an axis on the rim.
- A solution ends in finite time only by reaching the surface.
- If a solution continues for ever, its speed tends to zero. There are two reasons. The energy E is bounded and decreases along the flow at the rate of the square of the speed, so the integral of the squared speed over time is finite. And the gradient is bounded and Lipschitz continuous, so the velocity is uniformly continuous in time. If the speed did not tend to zero, there would be infinitely many disjoint time intervals of equal length on which it exceeds a fixed positive value, and the integral would diverge.
- Follow one everlasting solution along times that tend to infinity. If its positions converge to a point, we call this point an accumulation point of the solution. The gradient is zero there. The set of accumulation points of **one solution** is non-empty and connected, because it is the intersection of the closures of the orbit after each given time, which are compact, connected and nested. So if only finitely many zeros can be accumulation points, the solution converges to one of them.

The same holds when a solution is followed backwards.

The disk, the short axis and the middle axis are each preserved by the flow, by reflection symmetry.

**Four quantities.** The flow on an axis is decided by just two signs, one close to the centre and one at the end of the axis. We introduce the quantities from which these signs are read, with the notation of Papers II and III. For i = x, y put

$$
H_i(r^2)=\frac{1}{r}\,\frac{\partial E}{\partial q_i}(r\,e_i)\quad(0<r<1),\qquad A_i=H_i(0),\qquad T_i=H_i(1),
$$

where the end values are limits. $A_i$ gives the sign at the centre and $T_i$ the sign at the end of the axis. The shapes with $A_y$ = 0, $A_x$ = 0, $T_y$ = 0 and $T_x$ = 0 form the curves $Z_1$, $Z_2$, $\partial_1$ and $\partial_2$. By Proposition A of Paper III, the flow on the axes is settled at once.

| Condition | Flow on the half-axis |
|:---------------------------|:-------------------------------------------------|
| $A_i$ > 0, $T_i$ < 0 | one stationary point; inside it to the centre, outside it to the rim |
| $A_i$ > 0, $T_i$ ≥ 0 | everything to the centre |
| $A_i$ ≤ 0 | everything to the rim (then necessarily $T_i$ < 0) |

We collect what is used from Paper III.

- **Proposition A**: on each of the short and middle axes there is at most one pair of stationary points besides the centre, with the signs of the table above.
- **Proposition P**: for y < 1 the disk contains no stationary point off the axes.
- **Proposition I**: there is no interior stationary point off the disk.
- **Corollary 4**: the types of the stationary points. For y < 1, within the disk, the pair on the short axis, when present, consists of saddles, and the pair on the middle axis, when present, of maxima.

For y < 1 we write $S_\pm$ for the pair of saddles on the short axis and $M_\pm$ for the pair of maxima on the middle axis. In what follows, "saddle" and "maximum" refer to these two pairs only. The centre is called the centre even for shapes in which it is a saddle or a maximum.

## 3 Results

Let $\mathcal B$ be the set of all points of the disk that approach the centre O, including O itself. The boundary of $\mathcal B$ within the disk is called the **divide** and written Σ. A **stable branch** of a saddle is a flow line, consisting of points other than the saddle, that approaches the saddle.

**Theorem 1 (three different axes, and oblate spheroids).** Let the shape lie in D with y < 1. For the flow (1) on the disk Δ, the set that goes to the centre and the divide are as follows.

| Condition | Set $\mathcal B$ that goes to the centre | Divide Σ |
|:-----------------------------|:-------------------------|:--------------------------------|
| (a) $T_y$ ≥ 0 | the whole disk | none |
| (b) $T_y$ < 0 < $A_y$, $T_x$ ≥ 0 | the side between two lines | the two saddles and the two stable branches of each |
| (c) $T_y$ < 0 < $A_y$, $T_x$ < 0 | the inside of a ring | the ring formed by four flow lines, both maxima and both saddles |
| (d) $A_y$ ≤ 0 < $A_x$ | an open segment on the middle axis | the closure of the segment within the disk |
| (e) $A_x$ ≤ 0 | the centre alone | the centre alone |

The labels are those of Figure 1; case (d) is (d1) when $T_x$ < 0, so that there are maxima, and (d2) when $T_x$ ≥ 0, so that there are none. The five cases do not overlap and exhaust the shapes with y < 1, because $A_x$ > $A_y$ for y < 1 (Section 4) and $A_i$ ≤ 0 implies $T_i$ < 0.

In case (b), "the side between two lines" is the connected component containing the centre of the disk with Σ removed. Followed backwards, a stable branch reaches the rim in finite time if $T_x$ > 0, and approaches the end of the middle axis over infinite time if $T_x$ = 0. The segment in case (d) is the one between the two maxima if they exist, and the whole open middle axis if not.

In every case, **all points** other than those of $\mathcal B$, those on the stable branches of the saddles and the stationary points reach the rim in finite time. No solution starting in the disk approaches the rim **forwards** over infinite time.

**Theorem 2 (prolate spheroids and the ball).** Let the shape lie in D with y = 1.

- If z ≤ $b_p$, the centre is the only stationary point and the whole disk goes to the centre. There is no divide.
- If $b_p$ < z < $c_p$, every point stands still on the circle whose radius r is the unique solution of $H_x(r^2)=0$ (the stationary circle). Its inside goes to the centre, and the divide is the stationary circle. The points outside reach the rim in finite time.
- If z ≥ $c_p$, the centre alone is stationary, goes to the centre, and forms the divide. All other points reach the rim in finite time.

Here $b_p$ ≈ 2.065 and $c_p$ ≈ 4.724 are the values of z at which, for y = 1, $T_x$ (= $T_y$) and $A_x$ (= $A_y$) respectively are zero.

**The map of Paper II becomes a map of flows.** The four curves were found as the thresholds at which stationary points enter or leave through the centre or the ends of the axes. Theorem 1 shows that the same curves separate the types of flow (Figure 2). On each curve one quantity changes sign. For example, when $Z_1$ is crossed from right to left, $A_y$ becomes negative, the saddles on the short axis disappear, and the set that goes to the centre is reduced from an area to a line on the middle axis. Below the crossing X this leads from the band (b) to (d2); above X it leads from the inside of the ring (c) to (d1). At X itself, $A_y$ and $T_x$ vanish together.

![](p4en_fig2_map.pdf){width=66%}

**Figure 2.** Map of the types of flow. Horizontal: the short semi-axis y. Vertical: the long semi-axis z. The middle semi-axis is 1. The labels are the names of the types, as in Figure 1. Solid curves: a quantity at the centre ($A_x$, $A_y$) is zero. Dashed curves: a quantity at the end of an axis ($T_x$, $T_y$) is zero. Squares: thresholds of the spheroids; $c_o$ and $b_o$ are the values of y at which $A_y$ and $T_y$ vanish for z = 1. The star X is the crossing of $Z_1$ and $\partial_2$. The curves join the centres of the certified bands of Paper II; the statements are those of the theorems, not of the picture.

**Shapes on the curves.** The table includes the equalities. Let y < 1. On $\partial_1$ the whole disk goes to the centre. On $\partial_2$, where y is larger than at the crossing X, the lines of the divide, followed backwards, approach the ends of the middle axis over infinite time; at X, and where y is smaller, only the whole open middle axis goes to the centre. On $Z_1$ only a segment on the middle axis goes to the centre, on $Z_2$ only the centre. At the crossing X the centre is the only stationary point, and yet only the points of the middle axis arrive there.

**The number of stationary points does not decide the flow.** The shapes whose only stationary point is the centre fall into the three types (a), (d2) and (e) of Figure 1. In some of them the whole disk goes to the centre; in others everything but the centre leaves.

## 4 The flow between the axes

From here to the end of Section 6 let y < 1, except in the statement of Lemma R and in the proof of Theorem 2. By reflection symmetry it is enough to look at the quarter $q_x$ > 0, $q_y$ > 0 (the first quadrant). Put $a=(\partial E/\partial q_x)/q_x$ and $b=(\partial E/\partial q_y)/q_y$. The proof of Proposition P in Paper III gives, up to and including the rim,

$$
a-b=\Bigl(\frac1y-y\Bigr)C,\qquad C>0 .
\tag{3}
$$

C is continuous and positive on the whole closed disk, including the centre, both axes and the ends of the axes on the rim. In particular $A_x$ > $A_y$ at the centre. Paper III used (3) to show that there is no stationary point off the axes. Here the same formula is used to read the order of the flow. Put

$$
\mu=y^2\log q_y-\log q_x .
$$

By (1), $d(\log q_x)/dt=-a$ and $d(\log q_y)/dt=-b/y^2$; hence

$$
\frac{d\mu}{dt}=a-b=\Bigl(\frac1y-y\Bigr)C>0 .
\tag{4}
$$

**The quantity μ increases along every flow line off the axes**, and for a fixed shape the rate of increase has a positive lower bound. Away from the centre, μ tends to −∞ towards the middle axis and to +∞ towards the short axis. The flow lines run from the side of the middle axis to the side of the short axis and never turn back.

It follows that a flow line off the axes cannot, backwards, approach a point of the short axis other than the centre, nor, forwards, a point of the middle axis other than the centre. The increase of μ is, however, not the same as an increase of the angle seen from the centre. The angle may turn back on the way.

## 5 The rim lemma

In which direction the flow lines cross the rim has to be examined separately. Write a point of the rim as q = (cos β, sin β, 0) and put

$$
R(\beta)=q_x\frac{\partial E}{\partial q_x}+\frac{q_y}{y^2}\,\frac{\partial E}{\partial q_y}.
$$

Since $\frac12\,d(|q|^2)/dt=-R$, the flow is inward where R > 0 and outward where R < 0. At the two ends, R(0) = $T_x$ and R(π/2) = $T_y/y^2$.

If R only decreases as the angle grows, then the direction changes at most once along the rim, and the two end signs, of $T_x$ and $T_y$, tell everything. We therefore examine the sign of the derivative of R with respect to the angle. This derivative is necessarily zero on both axes and for y = 1. If the vanishing factor d sin 2β is divided out first, what remains stays away from zero and its sign can be verified.

**Lemma R (computer-assisted).** Let $d=y^{-2}-1$. The quotient

$$
K=\frac{1}{d\,\sin 2\beta}\,\frac{dR}{d\beta}
$$

extends continuously to the places where the denominator is zero (both axes and y = 1), and K < 0 for all angles and all shapes in D.

For y < 1 this means that **R only decreases from the end of the middle axis to the end of the short axis**. In particular $T_x$ > $T_y/y^2$. This inequality does not follow from C > 0 in (3) alone, because (3) compares two directions at the same point, not values at different points.

By Lemma R, the pattern of inflow and outflow along the rim is decided by the two signs at the ends of the axes. Where there is a point at which the direction changes, the signs alone do not give its position.

| Signs at the ends | Direction of the flow on the rim (first quadrant) |
|:-------------------------|:------------------------------------------|
| $T_y$ > 0 | inward everywhere |
| $T_y$ = 0 | zero at the end of the short axis, inward elsewhere |
| $T_y$ < 0 < $T_x$ | inward near the middle axis, outward near the short axis; one point between |
| $T_x$ = 0 | zero at the end of the middle axis, outward elsewhere |
| $T_x$ < 0 | outward everywhere |

**Outline of the proof.** The complete proof is in Sections 2 and 3 of the assembly document (see "Data and code"). We describe its course.

*Step 1: a formula on the rim.* On the rim q·v = −k, so (2) gives

$$
R=\Bigl\langle M\,\Phi(g)+P\,G(g)\Bigr\rangle,\qquad M=\sum_i\frac{q_i\xi_i}{\ell_i^2},\qquad P=\frac{k^2}{|Lv|^2}.
$$

If the integration is done in coordinates in which ξ rotates together with q, the point where the line of sight has length zero does not move when β moves, and one may differentiate under the integral.

*Step 2: removing the division.* Put c = cos 2β and w = d sin 2β. The integrand can be written in terms of c and w. In dR/dβ, the terms that pass through c carry the factor d sin 2β from the start. The terms that pass through w become, after averaging over the reflection, an odd function of w, so w can be factored out. The remaining K can therefore be computed without dividing by zero, both on the axes and for y = 1.

*Step 3: from points to the whole.* The variables are c, log(1/y) and log z, with 32, 14 and 19 Chebyshev points respectively, 8,512 points in all. Values at points alone do not give the sign everywhere. We therefore bound the size of K when it is continued to complex values, by an estimate derived by hand. The interpolation error is then at most 1/512 in each of the three directions. The error of the values at the points is at most $2^{-14}$, and interpolation magnifies it by at most 24.702. The total is at most

$$
\frac{60351}{8192000}<0.00737<\frac1{128}.
$$

*Step 4: the sign.* K was enclosed at the 8,512 points by interval arithmetic, and the upper end of the interpolating polynomial was examined box by box. Starting from the whole range, two subdivisions were made, and on each of the three terminal boxes the upper end of the polynomial was below −1/128 (the largest was about −0.0095). Hence K < 0 even after the error is added. ∎

The figures of the computation and the checks are given in Section 8.

**The tangency point is not reached.** Let $T_y$ < 0 < $T_x$. At the one point $\beta_*$ where the direction changes, the flow is tangent to the rim. There (3) gives a > 0 > b, so the angle is increasing. Suppose that a solution in the disk reaches this point in finite time, and let that time be 0. Consider the same expression as R inside the disk; it differs from its value on the rim by at most a constant times 1 − |q|. At time 0 the first derivative of |q|² is zero, so 1 − |q(t)| = o(t), and the time integral of this difference is only o(t²). The term R(β(t)) is $R'(\beta_*)\,\dot\beta_*\,t+o(t)$. Hence the expansion on the one side of time 0 is

$$
|q(t)|^2=1-R'(\beta_*)\,\dot\beta_*\,t^2+o(t^2).
$$

By Lemma R, $R'(\beta_*)$ < 0, and $\dot\beta_*$ > 0; so the right-hand side exceeds 1, which contradicts the solution's having been in the disk. The argument is the same forwards and backwards. In finite time, therefore, the rim is reached only where the flow is outward when moving forwards, and only where it is inward when moving backwards.

**Nor is the rim approached forwards over infinite time.** Off the axes, (3) prevents a and b from being zero together on the rim. So the gradient vanishes on the rim only at the end of the middle axis when $T_x$ = 0 and at the end of the short axis when $T_y$ = 0.

- *The end of the middle axis.* To approach it forwards from off the axes would require μ → −∞, against (4). On the middle axis itself, $H_x$ > 0 just before the end when $T_x$ = 0, so the flow goes to the centre.
- *The end of the short axis.* When $T_y$ = 0, Lemma R gives $R''(\pi/2)$ > 0. The second derivative with respect to the angle is continuous up to the surface, and the first derivative is zero on the short axis by reflection symmetry. So inside the disk, near this end, the same expression as R is at least its value $r^2H_y(r^2)/y^2$ on the short axis at the same radius. When $T_y$ = 0 this is positive for r < 1. The radius decreases near the end, and the end cannot be approached.

For y < 1 the gradient has only finitely many zeros, the rim included, so by Section 2 the destination is a single point. The forward destinations of a solution in the disk are thus exhausted by convergence to an interior stationary point and arrival at the rim in finite time.

## 6 The divide

### Following a saddle's branches backwards

Saddles exist when $T_y$ < 0 < $A_y$. Then the centre is a strict local minimum within the disk. By Corollary 4 of Paper III, the attracting direction at a saddle is parallel to the middle axis and the repelling direction is parallel to the short axis. By the stable manifold theorem there are two stable branches, which enter the saddle parallel to the middle axis from its two sides, and the points that converge to the saddle are the saddle itself and the points on these branches. By reflection symmetry one of them lies in the first quadrant.

Follow this branch backwards. The centre is a local minimum and cannot be reached backwards. A return to the same saddle would contradict the decrease of E. For the rest, we separate the case in which the branch continues for ever from the case in which it ends in finite time.

- *It continues for ever.* By (4), μ → −∞, so it cannot approach a point of the short axis. The destination can only be a maximum on the middle axis or, when $T_x$ = 0, the end of the middle axis.
- *It ends in finite time.* It arrives at a place where the rim is inward. By Section 2 this is not the end of an axis, so μ has a finite value $\mu_0$ on arrival.

The sign of $T_x$ decides which of these happens.

| $T_x$ | Maxima | Direction on the rim | Where the branch leads backwards |
|:-----:|:-----:|:-----------------------------|:-------------------------------|
| < 0 | yes | outward everywhere | a maximum (infinite time) |
| = 0 | no | outward except at the end | the end of the middle axis (infinite time) |
| > 0 | no | inward near the middle axis | the rim (finite time) |

### The ring closes: Theorem 1 (c)

For the shapes with five stationary points, all four branches start at a maximum and arrive at a saddle. By reflection they join up in the order

$$
M_+,\ S_+,\ M_-,\ S_-,\ M_+ .
$$

No branch crosses itself, and each stays in its own quadrant. The four branches together with both maxima and both saddles therefore form one simple closed curve. The angle grows by 2π in one turn, so the centre lies inside.

Flow lines do not cross, so the inside and the outside do not mix. A point inside cannot reach the rim. A maximum is a strict local maximum within the disk, so no other point approaches it forwards. The points that approach a saddle are all on the ring. The only destination left is the centre. A point outside cannot enter a neighbourhood of the centre and cannot approach a saddle or a maximum; so it leaves through the rim in finite time.

**Nothing circulates on the ring.** All four flow lines run from a maximum to a saddle. The ring is not a periodic orbit but a chain of stationary points joined by flow lines.

### Shapes without a ring: Theorem 1 (b)

![](p4en_fig3_cut.pdf){width=100%}

**Figure 3.** The divide for the fixed short semi-axis y = 0.8 and three values of the long semi-axis z, one above the curve $\partial_2$ of Figure 2, one on it and one below it. Left: there are maxima, and the ring closes. Middle: $T_x$ = 0, and the upper and lower lines extend to the ends of the middle axis on the rim (white circles). Right: the divide consists of two lines that reach the rim. The values of z are rounded. The pictures come from floating-point computation and are not used in the proof.

When $T_x$ ≥ 0 there are no maxima. The destinations on the two axes are given by the table of Section 2, so we look at the first quadrant. With r the distance from the centre,

$$
\mu=(y^2-1)\log r+y^2\log\sin\beta-\log\cos\beta ,
$$

and for fixed r, μ increases with the angle from −∞ to +∞. So the pair (μ, r) can serve as coordinates. By (4) the branch has at most one point for each μ and is a graph r = ρ(μ). As μ → +∞, ρ(μ) tends to the radius $r_y$ > 0 of the saddle. Among the points with the same μ, those with r < ρ(μ) are said to be on the **centre side** and those with r > ρ(μ) on the **rim side**. In Figure 3 the centre side is blue and the rim side orange.

*The range of the graph.* If $T_x$ > 0, the graph exists for μ > $\mu_0$ and reaches the rim as μ tends to $\mu_0$. If $T_x$ = 0, it extends over all μ and approaches the end of the middle axis on the rim as μ → −∞.

*Points on the centre side.* They cannot cross the branch, so they cannot reach the rim; and since they are not on the branch, they cannot approach the saddle. So they go to the centre.

*Points with μ ≤ $\mu_0$ (when $T_x$ > 0).* On the rim, too, μ increases with the angle, so the part of the rim with μ ≤ $\mu_0$ is entirely inward. In this range a point cannot leave through the rim. By (4) it passes $\mu_0$ in finite time, and at that moment it is inside the disk; so it enters the centre side and goes to the centre.

*Points on the rim side.* If such a solution continued for ever, then μ → +∞, and since r > ρ(μ) the radius could not tend to zero. It can approach neither the centre nor the saddle, so it leaves through the rim in finite time.

The four branches lie in different quadrants. The upper two join at the upper saddle and the lower two at the lower saddle, and the upper and lower lines do not meet within the disk. Only when $T_x$ = 0 do they share the ends of the middle axis on the rim.

**When there is a ring.** Among the shapes with saddles on the short axis ($T_y$ < 0 < $A_y$), the divide is therefore a ring exactly when $T_x$ < 0, that is, when there are five stationary points. Within this class the borderline is precisely the curve $\partial_2$.

### The remaining shapes: Theorem 1 (a), (d), (e)

In case (a), $T_y$ ≥ 0. By Lemma R, $T_x$ > $T_y/y^2$ ≥ 0, so the rim is inward except that the end of the short axis may be a zero. There are neither maxima nor saddles, so the centre is the only stationary point, and everything goes to the centre.

In cases (d) and (e), $A_y$ ≤ 0. We first show that no point off the middle axis approaches the centre. If $A_y$ < 0, then $|q_y|$ only grows near the centre, so the centre cannot be approached. If $A_y$ = 0, then $A_x$ > 0. Suppose that a point approaches the centre. Near the centre a ≥ $A_x$/2 > 0, so $q_x$ decreases exponentially. On the short axis, on the other hand, $H_y$ < 0 near the centre (Proposition A). Since b is smooth and even in $q_x$, there is a constant $C_0$ with $b\le C_0q_x^2$ near the centre. Hence

$$
\frac{d}{dt}\log|q_y|=-\frac{b}{y^2}\ \ge\ -\frac{C_0}{y^2}\,q_x^2 ,
$$

and the right-hand side has a finite integral over time. Then $\log|q_y|$ is bounded below, which contradicts $q_y\to0$.

So only points of the middle axis go to the centre, and the table of Section 2 gives their range. As for the other points, there are no saddles, and only a maximum itself approaches a maximum. Since $T_y$ < 0, the end of the short axis is not a zero; and when the end of the middle axis is a zero, it is not approached forwards, by Section 5. All remaining points therefore leave through the rim in finite time. This part of (d) and (e) does not use Lemma R.

### The boundary is exactly the divide

It remains to check that the lines found above make up the whole boundary of $\mathcal B$. In (b) and (c), every neighbourhood of a point on a branch, or of a saddle, contains both points that go to the centre and points that leave through the rim. The maxima in (c) are the ends of the branches. The set of points that go to the centre is open. The set of points that leave through the rim is open as well: where the rim is reached the flow is outward, so points that start nearby also arrive nearby. Hence there are no boundary points other than the branches, the saddles and the maxima.

In (a), (b) and (c), $\mathcal B$ is open, and each of its points is connected to the centre by a flow line. So $\mathcal B$ coincides with the connected component containing the centre of the disk with Σ removed. In (d) and (e), $\mathcal B$ has no interior, so its boundary is its closure within the disk. This proves Theorem 1. ∎

**Proof of Theorem 2.** For y = 1 the shape is unchanged by rotation about the longest axis. The flow is purely radial, with radial velocity $-r\,H_x(r^2)$, and Proposition A gives the sign. Where the flow moves outward, $T_x$ < 0, so near the rim the speed stays away from zero and the rim is reached in finite time. For z = $b_p$ the gradient vanishes on the whole rim, but $H_x$ > 0 inside, so everything goes to the centre. When there is a stationary circle, its two sides consist of points that go to the centre and points that leave through the rim, so the divide is the stationary circle. ∎

## 7 Starting off the disk

**Proposition 3.** Let the shape lie in D and let q(0) be an interior point with $q_z(0)$ ≠ 0. Along the solution of (1), $q_z$ keeps its sign and |$q_z$| decreases. Moreover, one of the following holds.

- *First case.* The solution reaches the surface in finite time, at a point where $q_z$ ≠ 0.
- *Second case.* The solution continues for ever and $q_z$ tends to zero exponentially. The solution converges to one point, which is a stationary point of the disk or a point of the rim where the gradient is zero.

*Proof.* By the proof of Proposition I in Paper III, $W=(\partial E/\partial q_z)/q_z$ is positive on the whole closed ball, and for a fixed shape one can take $0<m\le W\le M$. By (1), $d(\log|q_z|)/dt=-W/z^2$, so

$$
|q_z(0)|\,e^{-Mt/z^2}\ \le\ |q_z(t)|\ \le\ |q_z(0)|\,e^{-mt/z^2}.
$$

If the solution ends in finite time, it has reached the surface by Section 2, and the left inequality gives $q_z$ ≠ 0. If it continues for ever, the possible destinations are the stationary points of the disk and the zeros on the rim. For y < 1 these are finite in number, so by Section 2 there is a single limit. For y = 1, a solution on the longest axis approaches the centre. Any other solution stays, by reflection symmetry, in the plane containing the longest axis and the starting point, and its horizontal direction does not change. So the possible destinations lie on one radius of the closed disk. The stationary circle, and the rim when z = $b_p$, each meet this radius in one point only. The candidates are finite in number, and again by Section 2 there is a single limit. ∎

This proposition does not use Lemma R.

**What is left open.** The second case of Proposition 3 keeps the zeros on the rim among the possible destinations. Proposition 3, Theorem 1 and Theorem 2 are correct as they stand; what is open is whether these candidates are ever actual destinations. Zeros on the rim occur only for shapes exactly on $\partial_1$ or $\partial_2$, and for y = 1, z = $b_p$. We have shown that they are not approached from within the disk. From off the disk the situation is as follows.

- *Shapes with z = 1.* No solution approaches them. The middle and longest axes have equal length, so rotation about the short axis changes neither E, nor the measurement of length, nor the flow. One rotation that takes the starting point into the disk takes the whole solution into the disk. It maps the surface to the surface and zeros on the rim to zeros on the surface. So by Theorem 1 for y < 1, and by Theorem 2 for the ball, no solution approaches a zero on the rim.
- *Shapes on $\partial_2$ ($T_x$ = 0, y < 1).* If $q_y(0)$ ≠ 0, the end of the middle axis is not approached. At this end a = 0, so b < 0 by (3). By the smoothness shown in Section 2, $b=(\partial E/\partial q_y)/q_y$ extends continuously to this negative value from off the disk as well. So |$q_y$| grows near the end and cannot tend to zero. The case $q_y(0)$ = 0 is not excluded.
- *Shapes on $\partial_1$ ($T_y$ = 0, 1 < z, y < 1), and y = 1, z = $b_p$.* Not excluded.

"Not excluded" does not mean that such a solution exists.

## 8 Computation and checks

**What was computed.** Lemma R is the only new computation. Everything else rests on the results of Paper III and on proofs by hand. Interval arithmetic was done with Arb [4], and the values at the points were computed with 128 bits.

\Needspace{14\baselineskip}

| Item | Value |
|:------------------------------------------------------|:-------------------|
| points used for interpolation | 8,512 |
| additional check points off the table | 12 |
| points at which the two intervals did not meet | 0 |
| undecided points | 0 |
| boxes (of which terminal) | 5 (3) |
| largest upper end of the polynomial on a terminal box | about −0.0095 |
| threshold for acceptance | −1/128 ≈ −0.0078 |
| computing time (CPU time) | about 1.3 hours |

At every point K was enclosed along two separate computational paths, and the two intervals were checked to meet. Since the factors of angle and shape had been divided out beforehand, K stays away from zero on all of D. With the present bound for the polynomial, two subdivisions covered the whole range.

**Procedure.** The plan and the code were fixed by commits and run once, after audit and approval. Before that, a small trial at 36 points was used to check the running time and the behaviour of the code. Its result is not used in the proof.

**The checker stopped once.** This did not affect the conclusion, but we record it. The main computation ended normally. The checker that rereads its result rejected 1 item out of 2,926,250. A lower bound −0.4999956… for the real part of g had been rounded downwards to exactly −1/2 when it was recorded, and so failed the condition "greater than −1/2". For the error estimate, "at least −1/2" is enough: the derivatives of f are integrals of 1/(cosh s + g) and its powers, and then |cosh s + g| ≥ cosh s − 1/2 ≥ (cosh s)/2 (Section 3.3 of the assembly document). With the inequality in the checker changed to allow equality, the same record passed to the end. The earlier checker is kept in the public repository.

**Audit.** The error bound was derived by the implementation role and derived again independently by the design role and the audit role. In the audit, all 8,512 points were compared with a separate double-precision computation based on differences of R with respect to the angle; the largest difference was $1.7\times10^{-10}$. On the side of the theorem, the flow was traced numerically for 14 shapes, and no disagreement with the destinations stated in the theorem was found. These comparisons are floating-point computations and carry no guarantee.

## 9 Relation to earlier work

To the author's knowledge, no earlier study classifies the gradient flow of the angle energy on ellipsoids. The search was limited, and this is not a claim that none exists.

The closest work is that on gradient fields of convex bodies whose shape is varied.

**Shapes of convex bodies and gradient fields.** Domokos, Holmes and Lángi [7] consider the distance from the centre of mass of a homogeneous convex body to its surface, and study how the gradient field of this distance bifurcates within families of convex bodies. Domokos, Lángi and Szabó [8] classify convex bodies by the Morse–Smale complex of the same distance, that is, by the way in which stationary points are joined by flow lines. Their work is close to ours in that changes of a gradient field are followed as the shape varies. What differs is the quantity and the place: the present paper treats a function of the points inside an ellipsoid.

**The ring near the stationary circle.** That a ring survives near prolate spheroids is not new in itself. For y = 1 and $b_p$ < z < $c_p$, the flow within the disk does not move along the stationary circle and pushes away from it on both sides in the radial direction. General theorems state that such a curve persists nearby when the equation is changed slightly (Fenichel [5]; Hirsch, Pugh and Shub [6]). They do not say how far "slightly" extends. The present paper shows that the ring is closed for **every shape** with five stationary points and that, among the shapes with saddles on the short axis, the curve $T_x$ = 0 is the borderline between shapes with a ring and shapes without.

**Boundaries of basins.** Chiang, Hirsch and Wu [9] state that, under certain conditions, the boundary of the set attracted to a stable stationary point consists of the points that approach stationary points or periodic orbits on that boundary. The ring of Theorem 1 has this form. We do not use this general theory in the proof; we argue directly from the monotonicity of μ and the rim lemma. The degenerate shapes on the curves are covered by the same argument.

**Computer proofs of phase portraits.** Guckenheimer [10] gave a method for proving by computer the global structure of structurally stable planar vector fields, by attaching error estimates to numerically computed trajectories. Our proof does not rely on trajectories followed by computer; it proves the sign of a quantity over a whole rectangle of shapes. The trajectories mentioned in Section 8 serve only as a check.

## 10 Scope and open problems

**What is shown.** For every shape in D, including the shapes on the curves and on the edges, the destinations of the flow on the disk and the divide are determined. For points off the disk, the destinations are shown to be limited to the surface, the stationary points of the disk and the zeros on the rim.

**What is not shown.**

- *Shapes outside D.* Nothing is said about y < 5/16 or z > 6.
- *Classification of the whole interior.* We do not determine which points off the disk arrive where, except for shapes such as z = 1 that can be brought into the disk by symmetry. Nor have we studied the surface that extends the divide off the disk.
- *Solutions that approach a zero on the rim from off the disk.* The candidates of Section 7 remain.
- *Continuous deformation of the lines as the shape varies.* Theorem 1 is a classification for each fixed shape.
- *Finer form of the ring.* We have not examined whether the ring is smooth at the maxima, or how the area inside it changes.
- *After the surface is reached.* The flow ends at the surface.

**Assumptions and weak points.** The proof depends on the results of Paper III, in particular on C > 0, W > 0 and Proposition A. Lemma R depends on the correctness of the interval arithmetic, of the error bounds derived by hand, of the code and of the checker. The checker does not rederive all recorded bounds from the original formulas. The paper has not yet been externally refereed.

**Open problems.**

1. Classify the flow off the disk. Which interior points go to each of the stationary points of the disk?
2. Decide whether any solution approaches a zero on the rim from off the disk.
3. Study the motion when the point is given a mass. The flow of this paper only follows the downhill direction and has no momentum.

## Process and AI disclosure

This work was carried out by one human author together with several AI systems, under a division of roles. The author set the questions, approved the plans, decided on the adoption of the results, and is responsible for the content. In the computation that proves Lemma R, design, implementation, execution and audit were each assigned to a different role.

- **Design** (ChatGPT Codex, GPT-6.3 Astra, OpenAI): design of the proof of Lemma R and assembly of the theorems.
- **Implementation** (Claude Code, Claude Opus 5.6, Anthropic): error bounds, code and checker; checks of the design and of the assembly.
- **Execution** (ChatGPT, GPT-6.2, OpenAI): computation on the research computer.
- **Audit** (Claude, Claude Opus 5.6, Anthropic): audit of derivations, code and results; drafting of this manuscript.
- **Literature** (Perplexity): search for earlier work. The bibliographic data were checked by the audit role.

Exceptions and limits are as follows. The code of the small trial at 36 points alone was made on the design side and checked by the implementation role. The audit role also drafted the manuscript, so the audit is not independent of the manuscript. The draft was read by the design and implementation roles and by Gemini (Google) and Muse (Meta), which had taken part neither in the computation nor in the writing, and their comments were taken into account. This is not external peer review.

No AI system is an author. The author checked the complete Japanese manuscript and approved its publication on 28 December 2026. The auditing role translated this English version from the approved Japanese text.

## Data and code

Repository: <https://github.com/cotaxxxx/bg-triaxial-family>

| Item | Commit |
|:---------------------------------------|:---------------------------------------------|
| design of Lemma R | `e6cf88ebc0f8a09aaacae9edaf0c2cd1da361a6e` |
| independent check of the design; error bound | `1605b2ec8f5f974d18dba0b28b680802a70f4ad8` |
| bundle of the main computation | `7bfc5063732d5c3a060b92c55bec0455abc7ccc2` |
| result of the main computation | `2c297b10459db12cf5271e3c03593d9c74072d2b` |
| corrected checker and record of its pass | `ce1786bd07ea3659de855948c67ae729c77eafbc` |
| assembly of Theorems 1 and 2 and Proposition 3 | `618fbed307afe2381bc1448063440fa3978227d9` |
| independent check of the assembly | `a03ab33bb9e23f2c344fd5fd54b2c66e040f1dce` |
| comments on the draft (design role) | `60dcacf406abe21729faa67cbb819c9134b4f801` |
| comments on the draft (implementation role) | `aad5b29e23fce4d6ed9bdd2175d879152acc85af` |
| audit records and adoption | `60cf56d0ee93a4149e583e97757d6a86badc9c11` |

The Zenodo record of this paper also contains a reproduction archive with the bundle, the result of the computation, the assembly document, the audit records and the figure script.

The quantity written λ in the assembly document is μ in this paper. The letter was changed to avoid confusion with the λ of Paper I.

## References

[1] K. Furuta, *Saddle pairs, a saddle circle, and nothing else: stationary points of an angle energy across all spheroid shapes*, Version v1.0, Zenodo, 2026. doi:10.5281/zenodo.24495446

[2] K. Furuta, *A Map of the Angle Energy on Triaxial Ellipsoids: Four Threshold Curves of Stationary Points, with Reproduction Code and an Interactive Viewer*, Version 1.0, Zenodo, 2026. doi:10.5281/zenodo.24581453

[3] K. Furuta, *One, Three, Five, and Nothing Outside: Stationary Points of an Angle Energy on Triaxial Ellipsoids*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25695235

[4] F. Johansson, Arb: Efficient Arbitrary-Precision Midpoint-Radius Interval Arithmetic, *IEEE Trans. Comput.* 66 (2017), 1281–1292. doi:10.1109/TC.2017.2690633

[5] N. Fenichel, Persistence and Smoothness of Invariant Manifolds for Flows, *Indiana Univ. Math. J.* 21 (1971), 193–226. doi:10.1512/iumj.1972.21.21017

[6] M. W. Hirsch, C. C. Pugh, M. Shub, *Invariant Manifolds*, Lecture Notes in Mathematics 583, Springer, 1977. doi:10.1007/BFb0092042

[7] G. Domokos, P. Holmes, Z. Lángi, A Genealogy of Convex Solids Via Local and Global Bifurcations of Gradient Vector Fields, *J. Nonlinear Sci.* 26 (2016), 1789–1815. doi:10.1007/s00332-016-9319-4

[8] G. Domokos, Z. Lángi, T. Szabó, A topological classification of convex bodies, *Geom. Dedicata* 182 (2016), 95–116. doi:10.1007/s10711-015-0130-4

[9] H.-D. Chiang, M. W. Hirsch, F. F. Wu, Stability regions of nonlinear autonomous dynamical systems, *IEEE Trans. Autom. Control* 33 (1988), 16–27. doi:10.1109/9.357

[10] J. Guckenheimer, Phase portraits of planar vector fields: computer proofs, *Exp. Math.* 4 (1995), 153–165. doi:10.1080/10586458.1995.10504316

## Appendix. Title and abstract in Japanese

\begingroup\jafont\XeTeXlinebreaklocale "ja"\XeTeXlinebreakskip=0pt plus 1pt

**とどまるもの、出ていくもの**

**三軸楕円体の角度エネルギーが決める、点の行き先**

凸体の内部の点から表面を見回し、視線と表面の法線とのずれの角を二乗し、点を頂点として表面へ広がる細い錐の体積を重みにして平均した量を、角度エネルギーと呼ぶ。この連作の論文 III は、三本の軸の長さが違ってもよい楕円体について、この量の停留点がどこに何個あるかを決めた。停留点はすべて、最長軸に垂直で中心を通る切り口の円板の上にある。本論文は、そこから先を問う。円板の一点から、角度エネルギーがいちばん速く減る向きへ進み続けると、どこへ着くか。

三本の半軸を、短い順に y ≤ 1 ≤ z と書き、形は長方形 D = [5/16, 1] × [1, 6] の中だけを扱う。三本の長さがすべて違うとき、円板の点の行き先は、ほとんどの場合、二つしかない。中心へ近づくか、縁に達して外へ出るかである。例外は、停留点そのものと、鞍点へ近づく数本の曲線だけである。中心へ集まる範囲の形は、論文 II の四本の曲線を境目にして変わり、円板の全体、帯、閉じた輪の内側、中間軸の上の線分、中心の一点のどれかになる。輪ができるのは、停留点が 5 個ある形、つまり短軸と中間軸の両方に、中心以外の停留点の対がある形に限る。このとき、山と鞍点を交互に結ぶ四本の流線が輪をなし、その内側だけが中心へ集まる。短軸の対があって中間軸の対がないときは、輪は閉じず、分かれ目は、縁まで延びる二本の線になる。円板の外の点は、表面に達するか、円板へ限りなく近づいて一点に収束する。

証明の要は二つある。一つは、軸の間を進む流れの順序を決める単調な量で、論文 III で示した正値性から出る。もう一つは、縁での流れの出入りの型が、二つの軸の端の符号だけで決まるという補題で、8,512 点での区間計算と補間による計算機援用証明で示す。

\endgroup
