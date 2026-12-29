
## 5 Triaxial ellipsoids: on the axes

Consider a point q = $re_i$ (0 < r < 1) on the i-th axis. Let j and m be the other two indices, and write s = r². Put

@@16

@@17

and $G_i=A_i-B$.

**Lemma 3.** On an axis the gradient of F points along the axis, and

@@18

$G_i$ is continuous and strictly decreasing on [0, 1]. Hence there is a stationary point other than the centre on the i-th axis if and only if

@@19

and then there is exactly one pair, symmetric about the centre.

*Proof.* By reflection the components perpendicular to the axis are 0.

The entropy term: a coordinate of the sphere is uniformly distributed on [−1, 1], so $D(r)=\frac12\int_{-1}^1(1-rt)\log(1-rt)\,dt$. Differentiating and pairing ±t gives $D'(r)=\int_0^1t\,\mathrm{artanh}(rt)\,dt$, and integration by parts gives $D'(r)=rB(r^2)$.

The distance term: in the polar coordinates of Lemma 2, $\partial_iU=\frac32\langle l_i^2n_iR^2/|Ln|^2\rangle$ with $R=rn_i+\sqrt{1-s+sn_i^2}$. Pairing n with −n, $R(n)^2-R(-n)^2=4rn_i\sqrt{1-s+sn_i^2}$, so $\partial_iU=3r\langle l_i^2n_i^2\sqrt{1-s+sn_i^2}/|Ln|^2\rangle$. Fix $|n_i|=t$ and average over the remaining circle. For positive P and Q the mean of $(P\cos^2\psi+Q\sin^2\psi)^{-1}$ is $1/\sqrt{PQ}$, so the mean of $l_i^2/|Ln|^2$ is $W_i(t)$. Hence $\partial_iU=rA_i(s)$, and (7) follows.

$\sqrt{1-s+st^2}$ decreases with s, and $1/(1-st^2)$ increases. So $A_i$ decreases, B increases, and $G_i$ is strictly decreasing. Continuity on [0, 1] follows by dominated convergence. ∎

Since $B(0)=\frac13$ and $B(1)=\frac12$,

@@20

$C_i$ is the second derivative at the centre in the direction i (divide (7) by r and let r → 0). $S_i$ is the outward derivative at the surface.

**Lemma 4.** If $l_i<l_j$, then $G_i(s)<G_j(s)$ for all 0 ≤ s ≤ 1. For the longest axis $S_3\ge\frac14$, and there is no stationary point on it besides the centre. Moreover $C_1+C_2+C_3=2$.

*Proof.* Let $l_i<l_j$ and let m be the remaining index. Then $l_j/l_i>1>l_i/l_j$ and $l_m/l_i>l_m/l_j$, so $W_i<W_j$ for t < 1. For the longest axis both ratios are at most 1, so $W_3\ge1$ and $S_3\ge3\int_0^1t^3dt-\frac12=\frac14$. Since $G_3$ decreases, it is positive on the whole of [0, 1]. The sum follows from $\sum_i l_i^2n_i^2/|Ln|^2=1$. ∎

## 6 Triaxial ellipsoids: the theorem

**Theorem 2.** For an ellipsoid whose three semi-axes $l_1<l_2<l_3$ are all different, the following holds.

1. The stationary points are the centre, one pair on the shortest axis (when $C_1>0>S_1$) and one pair on the middle axis (when $C_2>0>S_2$), and no others. Their number is 1, 3 or 5. The place of a pair is given by the unique solution 0 < $s_i$ < 1 of $G_i(s_i)=0$: it is $q=\pm\sqrt{s_i}\,e_i$, in the original lengths at the distance $l_i\sqrt{s_i}$ from the centre.
2. Each of the numbers 1, 3 and 5 does occur.
3. The pair on the shortest axis consists of nondegenerate saddles of index 1, the pair on the middle axis of nondegenerate saddles of index 2. When both pairs are present, the pair on the middle axis is farther from the centre.
4. The type of the centre is decided by the signs of $C_1$ and $C_2$: a minimum if $C_1>0$, a saddle of index 1 if $C_1<0<C_2$, a saddle of index 2 if $C_2<0$. For $C_1=0$ and for $C_2=0$ it is a degenerate saddle. There is no maximum, neither at the centre nor anywhere else.

The index is the number of negative eigenvalues of the Hessian, counted with multiplicity. The centre has index 0 when $C_1=0$ and index 1 when $C_2=0$; in both cases it has one eigenvalue 0. In that direction F descends to fourth order, so even with index 0 the centre is a saddle and not a minimum.

*Proof.* Part 1 follows from the corollary of Lemma 2 and from Lemmas 3 and 4. For part 2, examples are given in Section 7.

Part 4: by reflection the Hessian at the centre is diag($C_1,C_2,C_3$). By Lemma 4, $C_1<C_2<C_3$ and $C_3>S_3>0$. When $C_i=0$, (7) gives $F(re_i)-F(0)=\int_0^r\rho\,G_i(\rho^2)\,d\rho<0$ on that axis, a descent, while F ascends along the longest axis. So the centre is a saddle. The descent is $\frac14G_i'(0)\,r^4+O(r^6)$, and $G_i'(0)<0$ because $A_i'(0)<0<B'(0)$.

Part 3: at the pair the second derivative of F along the axis is $2sG_i'(s)<0$ (that $G_i'(s)<0$ is seen by differentiating inside the integrals for s < 1). For a direction j perpendicular to the axis, differentiate both sides of (6) with respect to $q_j$ and insert $q_j=0$ and $\partial_iF=0$. The right-hand side is $q_j$ times a continuous function, so continuity of $M_{ij}$ is enough. Dividing both sides by $q_i$ gives $\partial_{jj}F=(l_j^2-l_i^2)M_{ij}$. The mixed second derivatives are 0 by reflection. So the signs are (−, +, +) for the pair on the shortest axis and (−, −, +) for the pair on the middle axis. When both pairs are present, let the pair on the shortest axis be at $s=s_1$ and the pair on the middle axis at $s=s_2$. From $G_2(s_1)>G_1(s_1)=0=G_2(s_2)$ and the monotonicity of $G_2$ we get $s_1<s_2$; since $l_1<l_2$, the pair on the middle axis is farther away in physical distance as well. ∎

## 7 The map of shapes

Which pairs are present can be read off in the plane of shapes. Divide by the middle axis and put

@@21

Scaling the ellipsoid does not change its pattern of stationary points, so these two numbers determine the shape.

**Theorem 3.** Each of $C_1=0$, $S_1=0$, $C_2=0$ and $S_2=0$ is a single smooth curve y = y(x), defined for x in the following range. Here $\lambda_1,\dots,\lambda_4$ are the four axis ratios of Section 8.

| Curve | Range of x | As x grows, y | End at small x | End at x = 1 |
|:---------|:--------------|:---------|:-----------------------|:-------------|
| $C_1=0$ | $\lambda_1$ ≤ x ≤ 1 | increases | ($\lambda_1$, 1) | y = $\lambda_4$ |
| $S_1=0$ | $\lambda_2$ ≤ x ≤ 1 | increases | ($\lambda_2$, 1) | y = $\lambda_3$ |
| $C_2=0$ | 0 < x ≤ 1 | decreases | y → 8 as x → 0 | y = $\lambda_4$ |
| $S_2=0$ | 0 < x ≤ 1 | decreases | y tends to a value ≤ 5 as x → 0 | y = $\lambda_3$ |

In the region 0 < x < 1 < y only $C_1=0$ and $S_2=0$ meet, and they cross at exactly one point. There are 5 stationary points exactly in the open region between these two curves that spreads from the crossing point to the edge x = 1.

*Proof.* In (9) the two ratios in $W_1$ are 1/x and y/x, and those in $W_2$ are x and y. So $C_1,S_1,C_2,S_2$ are all strictly decreasing in y. In x, $C_1$ and $S_1$ are strictly increasing, $C_2$ and $S_2$ strictly decreasing. As y → ∞, $W_1$ and $W_2$ tend to 0 for t < 1, so $C_i\to-\frac13$ and $S_i\to-\frac12$.

Hence on a line of fixed x (a horizontal line in Figure 3) each of the four quantities vanishes for at most one y. If its value at y = 1 is positive there is exactly one such y; if it is 0, then y = 1 is the one; if it is negative there is none. At y = 1 the middle axis equals the longest, so $C_2>S_2>0$ by Lemma 4, and the curves $C_2=0$ and $S_2=0$ are defined for all 0 < x ≤ 1. At y = 1, $C_1$ and $S_1$ change sign at the axis ratios $\lambda_1$ and $\lambda_2$ of Section 8, so their curves are defined for x ≥ $\lambda_1$ and x ≥ $\lambda_2$ respectively. The expressions (9) can be differentiated inside the integral any number of times with respect to the axis ratios (on bounded closed intervals of positive axis ratios the denominators in $W_i$ are uniformly positive). For 0 < t < 1 the partial derivatives of $W_1$ and $W_2$ in y are both negative, and those in x are positive and negative respectively; these signs survive the integration. So, by the implicit function theorem, the curves are smooth, and the signs of the partial derivatives decide the direction in which they slope. As x → 0, for t > 0, $W_2\to1/\bigl(t\sqrt{t^2+y^2(1-t^2)}\bigr)$. For y ≥ 1 we have $t^2W_2\le t$, so the limit may be taken inside the integral, and $C_2+\frac13\to3\int_0^1\frac{t\,dt}{\sqrt{t^2+y^2(1-t^2)}}=\frac3{1+y}$. The right-hand side is strictly decreasing in y and equals $\frac13$ at y = 8, so the curve $C_2=0$ tends to y = 8. On the curve $S_2=0$ we have $\frac12<C_2+\frac13<\frac3{1+y}$, hence y < 5. Since y grows as x decreases, it tends to a value at most 5 as x → 0.

For 0 < x < 1 we have $C_i>S_i$ and $G_1<G_2$. So, at the same x, $S_1=0$ lies to the left of $C_1=0$, $S_2=0$ to the left of $C_2=0$, $C_1=0$ to the left of $C_2=0$, and $S_1=0$ to the left of $S_2=0$ (as in Figure 3, "left" means smaller y). Therefore only $C_1=0$ and $S_2=0$ can meet. At x = $\lambda_1$ the curve $C_1=0$ is at y = 1 and $S_2=0$ is to the right of it. At x = 1, by Section 8, $C_1=0$ is at y = $\lambda_4$ and $S_2=0$ at y = $\lambda_3<\lambda_4$. One of the curves increases and the other decreases, so they cross exactly once. Since $C_2>C_1$ and $S_1<S_2$, both pairs are present if and only if $C_1>0>S_2$. If $x_*$ is the x-coordinate of the crossing point, this is the region $x_*<x<1$ to the right of $S_2=0$ and to the left of $C_1=0$. At the crossing point itself $C_1=0=S_2$, and the only interior stationary point is the degenerate centre. ∎

![](p6en_fig3_map.pdf){width=88%}

**Figure 3.** The map of shapes. The numbers are the numbers of stationary points. The left edge (y = 1) and the top edge (x = 1) are the spheroids, and the ends of the curves are the four axis ratios of Section 8. The crossing point is approximately (x, y) ≈ (0.6185, 2.868). As x → 0 the curve $C_2=0$ tends to y = 8. The figure and the value of the crossing point come from floating-point computation; they are approximate and are not used in the proofs.

**Three examples.** For the semi-axes ($l_1,l_2,l_3$) the following can be checked by hand.

*Five points: (19/20, 1, 3).* First take (1, 1, 3). In the notation of Section 8, $Z(3)=\frac98\bigl(1-\frac{\arctan\sqrt8}{\sqrt8}\bigr)<\frac34$, because $\arctan\sqrt8$ > π/3 > 1 and $\sqrt8$ < 3. By (13), $C_1+\frac13=\frac32(1-Z)>\frac38$, and by (14), $S_2+\frac12=\frac{2\cdot3+1}{(3+1)^2}=\frac7{16}$. When x is lowered from 1 to 19/20, each of the two brackets in $W_1$ grows at most by the factor $x^{-2}$, and one bracket in $W_2$ shrinks at most by the factor $x^2$. Hence

@@22

If $C_1>0>S_2$, then $S_1<S_2<0$ and $C_2>C_1>0$, so both pairs are present.

*Three points: (1/2, 1, 33/32).* For (1/2, 1, 1), $C_1+\frac13=\int_0^1\frac{dt}{1-\frac34t^2}-1>\frac14+\frac9{80}=\frac{29}{80}$. When y is raised to 33/32, $W_1$ keeps at least the fraction 32/33, so $C_1+\frac13>\frac{32}{33}\cdot\frac{29}{80}>\frac13$. Since 1/2 < $\lambda_2$, we have $S_1<0$ at y = 1, and $S_1$ decreases with y; so $S_1<0$ here too, and there is a pair on the shortest axis. For x < 1 the curve $S_2=0$ lies at y > $\lambda_3$, so for y < $\lambda_3$ we have $S_2>0$ and there is no pair on the middle axis.

*One point: (1/4, 1, 2).* Since 1/4 < $\lambda_1$, $C_1<0$ for the same reason; since 2 < $\lambda_3$, $S_2>0$. Only the centre is stationary.

The inequalities $\frac13<\lambda_1$ and $\frac12<\lambda_2$ used here are proved at the end of Section 8. ∎

## 8 Spheroids

When two semi-axes are equal we write them as 1, 1, λ. The shape is oblate for λ < 1 and prolate for λ > 1.

**Theorem 4.** There are four axis ratios $\lambda_1<\lambda_2<1<\lambda_3<\lambda_4$, and the stationary points are as in the following table.

| Axis ratio | Type of the centre | Stationary points besides the centre |
|:------------------------|:----------------------|:-----------------------------------|
| 0 < λ < $\lambda_1$ | saddle, index 1 | none |
| λ = $\lambda_1$ | degenerate saddle | none |
| $\lambda_1$ < λ < $\lambda_2$ | minimum | a pair on the axis of rotation; saddles of index 1 |
| $\lambda_2$ ≤ λ ≤ $\lambda_3$ | minimum | none |
| $\lambda_3$ < λ < $\lambda_4$ | minimum | a circle in the equatorial plane; flat along the circle, descent in the radial direction, ascent in the axial direction |
| λ = $\lambda_4$ | degenerate saddle | none |
| $\lambda_4$ < λ | saddle, index 2 | none |

The four axis ratios are the unique roots of the following equations.

@@23

Here

@@24

where I(λ) is $\arctan\sqrt{\lambda^2-1}/\sqrt{\lambda^2-1}$ for λ > 1 and $\mathrm{artanh}\sqrt{1-\lambda^2}/\sqrt{1-\lambda^2}$ for λ < 1. At λ = 1 we read these by continuous extension: I(1) = 1 and Z(1) = 1/3. Approximate values are $\lambda_1$ ≈ 0.339347, $\lambda_2$ ≈ 0.595813 and $\lambda_4$ ≈ 5.775962.

*Proof.* For λ ≠ 1, by the corollary of Lemma 2, a stationary point lies on the axis of rotation or in the equatorial plane. In the equatorial plane F is invariant under rotation, so it suffices to look at one axis. Let z be the index of the axis of rotation and e that of an equatorial axis. Then

@@25

For 0 < t < 1, $W_z$ is strictly increasing in λ and $W_e$ strictly decreasing. From (9) and $2\int t^2W_e+\int t^2W_z=1$ we get

@@26

Z increases strictly from 0 to 1 with λ, so $C_z=0$ is equivalent to Z = 1/9 and $C_e=0$ to Z = 7/9, with one root each. At λ = 1 we have Z = 1/3, so $\lambda_1<1<\lambda_4$.

At the surface, integration with the substitutions $u=t^2$ and $u=1-t^2$ gives

@@27

At λ = 1 both are 1/4 by continuous extension. As λ → 0, $S_z\to-\frac12$, so $S_z=0$ has a single root $\lambda_2$ in 0 < λ < 1. The equation in (10), with the denominator cleared, also holds at λ = 1, but that root is spurious. $S_e=0$ is $\lambda^2-2\lambda-1=0$, with the positive root $1+\sqrt2$.

$C_z>S_z$ and the monotonicity in λ give $\lambda_1<\lambda_2$; $C_e>S_e$ gives $\lambda_3<\lambda_4$. By (8), there is a pair on the axis of rotation if and only if $\lambda_1<\lambda<\lambda_2$, and there are stationary points in the equatorial plane other than the centre if and only if $\lambda_3<\lambda<\lambda_4$. For the sphere G(0) = 2/3 and G(1) = 1/4 in every direction, and since G decreases it is positive on the whole of [0, 1]. F increases all the way outwards from the centre, so the centre is the only stationary point, and it is a nondegenerate global minimum.

The types follow by the same computation as in Theorem 2. The Hessian at the centre is diag($C_e,C_e,C_z$). At $\lambda_1$, $C_z=0$; F descends to fourth order along the axis of rotation and ascends in the equatorial directions. At $\lambda_4$, $C_e=0$; F descends to fourth order in the equatorial directions and ascends along the axis of rotation. On the equatorial circle the gradient is 0 along the whole circle, so the eigenvalue in the direction of the circle is 0; in the radial direction it is $2sG_e'(s)<0$, and in the axial direction $(\lambda^2-1)M>0$. ∎

**Bounds by hand.** We prove $\lambda_1>\frac13$ and $\lambda_2>\frac12$, used in Section 7.

*$\lambda_1$ > 1/3.* At λ = 1/3 we have Z = (I − 1)/8 with $I=\frac3{\sqrt2}\log(1+\sqrt2)$. Put $u=\sqrt2-1$; then $\log(1+\sqrt2)=2\,\mathrm{artanh}\,u$. In the series $\mathrm{artanh}\,u=u+\frac{u^3}3+\frac{u^5}5+\cdots$ replace every denominator from the third order on by 3; this gives $\mathrm{artanh}\,u<u+\frac{u^3}{3(1-u^2)}$. Since $1-u^2=2u$, the right-hand side is $u+\frac{u^2}6$, and $\log(1+\sqrt2)<2u+\frac{u^2}3=\frac{4\sqrt2}3-1$. Hence $I=\frac3{\sqrt2}\log(1+\sqrt2)<4-\dfrac{3}{\sqrt2}$. From $27^2>2\cdot19^2$ we have $\dfrac3{\sqrt2}>\dfrac{19}9$, so $I<\dfrac{17}9$ and Z < 1/9.

*$\lambda_2$ > 1/2.* At λ = 1/2 we have $S_z+\frac12=\frac23\bigl(\log4-\frac34\bigr)$, and log 4 < 3/2 (because $e^3>16$) gives $S_z<0$. ∎

![](p6en_fig4_spheroid.pdf){width=88%}

**Figure 4.** Positions of the stationary points of spheroids. Vertical: the position as a fraction of the distance from the centre to the surface. The thick line marks the range where the centre is a minimum, the dashed lines the ranges where it is a saddle. The horizontal scale is logarithmic. The figure comes from floating-point computation; it is approximate and is not used in the proofs.

**From three axes to spheroids.** Fix y with $\lambda_3<y<\lambda_4$ and let x approach 1. By Theorem 3 both pairs are present when x is close enough to 1. $G_i$ is continuous in the axis ratios and s, and the limiting equation $G_e(s)=0$ has a single root, so the two pairs approach the same radius. At x = 1 the whole circle of that radius becomes stationary. In this way the 5 stationary points connect with "the centre and a circle" of the spheroid. If y is fixed at $\lambda_3$, then for x < 1 near 1 only the pair on the shortest axis is present, and it leaves through the surface as x → 1. If y is fixed at $\lambda_4$, only the pair on the middle axis is present, and it gathers at the centre as x → 1. In both cases no circle appears in the interior at x = 1.

**At the surface.** Fix a shape with $S_i=0$. Then the pair is not in the interior; the gradient, seen from inside, vanishes at the two ends of that axis. It dies out slowly on the way to the surface. Carrying out the integration,

@@28

Since $\sqrt{1-s+st^2}\ge t$, $A_i'(s)$ is bounded up to s = 1, and as δ = 1 − s → 0 we get $G_i(s)=\frac\delta4\log\frac1\delta+O(\delta)$.

## 9 Comparison with the squared angle

We compare the case where the three semi-axes are all different. The coordinates (y, z) of shapes in Paper III correspond to (x, y) here.

| | θ² (Paper III) | −log cos θ (this paper) |
|:-----------------|:------------------------------|:------------------------------|
| possible numbers | 1, 3, 5 | 1, 3, 5 |
| places besides the centre | at most one pair each on the shortest and middle axes | at most one pair each on the shortest and middle axes |
| shapes covered | the rectangle 5/16 ≤ x ≤ 1, 1 ≤ y ≤ 6 | all |
| proof | includes computer-assisted proof | by hand only |

What the two have in common is the possible numbers and the axes on which the pairs appear. The thresholds lie in different places, so **one and the same ellipsoid can have different numbers of stationary points under the two measures.** For example, at (x, y) = (0.32, 2.31), the table in Section 3 of Paper III gives one pair on the middle axis for θ², 3 stationary points in all. For −log cos θ, x < 1/3 < $\lambda_1$ gives $C_1<0$ and y < $\lambda_3$ gives $S_2>0$, so there is only the centre, 1 point.

The way the pairs come and go differs as well. In Paper III, when the longest and middle axes were kept fixed and the shortest was made shorter, the pair on the middle axis could vanish and then appear again. For −log cos θ both $C_2$ and $S_2$ decrease with x, so the values of x for which the middle axis carries a pair form a single interval, and a pair that has vanished does not return.

This paper does not explain why the numbers and the axes agree to this extent. The two quantities are different, and neither result follows from the other.

What made a proof by hand possible is that the logarithm turns the division into a subtraction, so that formula (1) is available. Rotating the point and the variable of integration together, and dividing the radial derivative on an axis by the radius, were already used in Paper III; but the signs needed there were verified by computer. With the logarithm the entropy term depends only on |q|, so it drops out under the rotation, and the question of direction is settled by the distance term alone. On the axes $A_i$ decreases and B increases, so the difference decreases from one end to the other. For θ² this step of turning a division into a subtraction is not available, and the present proof of the signs cannot be carried over as it stands.

Even so, it was the earlier papers that taught us what to prove: the pairs on the axes, the equatorial circle, the four thresholds, and that there is nothing else. These are what Papers I and III found, over a long time.

## 10 Relation to earlier work

To the author's knowledge, no earlier work counting the stationary points of this quantity inside an ellipsoid has been found. The search was limited, and this is not a claim that none exists.

**−log cos θ.** For a direction x from the origin and a normal n, optimal transport with the cost −log⟨n, x⟩ has been used for constructing convex bodies with prescribed curvature (Oliker [4], Bertrand [5]). Since the angle θ is the same, the function is the same as ours. There, however, the point (the origin) is fixed and the convex body is sought; here the convex body is fixed and the point moves.

**The entropy of convex bodies.** The mean, uniform in the direction of the normal, of the logarithm of the distance from an interior point to the tangent plane (the h of Section 1) has been used in the study of the Gauss curvature flow. For centrally symmetric convex bodies this begins with Firey [7]. Guan and Ni [8] defined the entropy of a convex body as the supremum of this mean when the point moves in the interior, and showed that the supremum is attained at a unique point, which lies in the interior. Andrews, Guan and Ni [9] extended this to a family of powers. Our quantity also contains the logarithm of the distance to the surface point (the r of Section 1), and its weight is not the uniform measure on the sphere but the volume of the cones. That is why the stationary point need not be unique.

**Logarithmic potential.** U is the logarithmic potential of the uniform ellipsoid with its sign changed, divided by the volume. Sakata [10] studies the stationary points of potentials given by powers and by the logarithm of the distance, for general bodies including convex ones. That the logarithmic potential of an ellipse in the plane is a quadratic polynomial inside the ellipse has long been known (see Carrillo et al. [11] and the references there); a proof is included in Section 3 for the convenience of the reader. What is new here is the study of the quantity obtained by subtracting the relative entropy from it.

**The cone-volume measure.** Assigning a measure to the surface of a convex body by the volumes of cones is central to the logarithmic Minkowski problem (Böröczky et al. [12]). There the measure is given and the convex body is sought.

## 11 Scope and open problems

**What is shown.** For ellipses in the plane and for all three-dimensional ellipsoids, we have determined the places, the number and the types of the stationary points of the mean of −log cos θ weighted by the volume of the cones.

**What is not shown.**

- *Convex bodies other than ellipsoids.* A formula like the splitting of Lemma 1 can be written for general convex bodies, but this paper uses the fact that for ellipsoids the relative entropy term depends only on |q|. Conditions under which something similar holds for other convex bodies have not been examined.
- *Four and more dimensions.* Not treated.
- *The case of θ².* This paper gives no proof that would remove the computational assumptions from the result of Paper I on θ² for all axis ratios.
- *The flow.* The flow between the stationary points was studied for θ² in Paper IV [13]. For −log cos θ it has not been studied.

**Next problems.**

1. For three different axes, why do θ² and −log cos θ share the possible numbers and the axes on which the pairs appear? For which ways of measuring does this persist?
2. What is the largest possible number of stationary points for an ellipsoid in d dimensions whose semi-axes are all different?
3. Does the flow have the same form for −log cos θ? Can that be proved by hand?

## Process and AI disclosure

This research was carried out by one author and several AI systems with separate roles. The author posed the question, decided to change the way of measuring and to study what follows, and decided which results to adopt; the author is responsible for the content. Design, checking and audit were assigned to AIs in separate conversations. One AI makes, the author judges, and another AI checks. The author calls this way of working the AI-I-AI Verification Cycle.

- **Design** (ChatGPT Codex, GPT-6.3 Astra, OpenAI): proofs for spheroids and triaxial ellipsoids; a proof for the ellipse in the plane.
- **Checking** (Claude Code, Claude Opus 5.6, Anthropic): independent check of the proofs. Before opening the design documents it derived the main conclusions itself and recorded them.
- **Audit** (Claude, Claude Opus 5.6, Anthropic): discovery of the splitting and trial computations, audit of the proofs, a proof for the ellipse in the plane, and drafting of this manuscript.
- **Literature** (Perplexity): search for earlier work.

For the triaxial case the audit role wrote the outline of a separate proof before the design document existed, and kept it sealed. Design, checking and audit reached the same conclusion. The checking role, however, had already read the design document for spheroids, and so knew the choice of polar coordinates and the way the expression on the axes is divided. In the check for spheroids the definitions had been left out of the request by mistake, so the checking role saw the opening and the defining formulas of the design document before its own computation. For the ellipse in the plane the audit and design roles each wrote a proof without seeing the other's answer, and reached the same conclusion. The proof in the text is that of the audit role; formula (3) and the expression of the position of the pair in the original lengths are due to the design role. The checking role verified this proof from the text of the draft alone, without seeing the design role's proof or the separate proof written earlier by the audit role. The audit role also wrote the manuscript, so the audit is not independent of the manuscript.

For version 0.3 of the Japanese draft the checking role rederived the formulas and proofs from the draft and compared the figures with the text; the design role checked the agreement with the designs and the comparison with Paper III. The parts changed in version 0.4 were checked once more by the checking role, and one error found there was corrected. The content of the earlier work and the bibliographic data were covered by neither check; the audit role examined them. The example in which the numbers differ between the two measures (Section 9) was found by the design role. The draft was also read by Gemini (Google), Muse (Meta) and Copilot (Microsoft), which took no part in the design or the writing, and their comments were taken into account. The paper has not been externally refereed. ENGLISHNOTE

AI systems are not authors.

## Data and code

Repository: <https://github.com/cotaxxxx/bg-triaxial-family>

| Item | commit |
|:-------------------------------|:---------------------------------------------|
| proof for spheroids | `6006d00a85babee8666ff39d8a6ae5b6cc8365cf` |
| its independent check | `67c6043284f90c760eaf53414e3f86d32deb1484` |
| proof for triaxial ellipsoids | `861566458820562664e0301a2e49aa4fdfe9ee26` |
| its independent check | `5e91d66cb5445f4b5cd05d3397a886ca11c295f9` |
| proof for the ellipse in the plane | `94f9163c42bf2e4ba0488368fa4f9a0e82884b56` |
| separate proof for the ellipse by the audit role | `9633515ec37667447a0cab34095acea56c981665` |
| review of draft v0.3 by the design role | `354040bd1b7d2f4e5efa72f384e150f6b021bf7b` |
| review of draft v0.3 by the checking role, including the plane case | `04e2b9e4005e8d29e5020bb3546b68e179a2889c` |
| check of the changes in draft v0.4 | `3e1bd59bb50223c37a19f0c6de7c42b0f146c7da` |

No computer calculation is used in the proofs. Only the figures and the approximate values come from floating-point computation.

## Acknowledgements

Paul Richard Halmos wrote that what one does, when trying to prove a theorem, is trial and error, experimentation and guesswork [15]. Jonathan Borwein and David Bailey showed that experiment with the computer can be a sound way of doing mathematics [14]. This work owes much to the thinking of all three, and the author records here his deep respect and gratitude.

The sign ∎ that closes the proofs in this paper is the one Halmos brought into mathematics.

Finally, to each of the AIs: thank you for working without a sabbath.

\begin{flushright}
Experimental Engineer\\
DAYBREAK project\\
Katsushi Furuta
\end{flushright}
