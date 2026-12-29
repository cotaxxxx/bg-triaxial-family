
## 4 Stationary points: one pair at most on each axis

From now on the axes are numbered from the shortest: $l_1\le l_2\le\cdots\le l_d$.

**No stationary point has nonzero coordinates on axes of different lengths.** In (3), only $l_i^2/(1+\tau l_i^2)$ depends on i, and for τ > 0 it increases strictly with $l_i$. The other factors are positive. So at every point with $|q|<1$

@@23

If neither $q_i$ nor $q_j$ is 0 at a stationary point, then (4) gives $c_i(q)=B(r^2)=c_j(q)$, and hence $l_i=l_j$. If all semi-axes are different, stationary points lie only on the axes.

**On the axes.** Let q = $re_i$. With the substitution $y=\tau l_i^2$ we have $1-x_\tau=\frac{1+(1-s)y}{1+y}$. Writing $A_i(s)$ for $c_i(re_i)$, we get

@@24

$A_i$ is the distance term and B the entropy term; s = $r^2$ is 0 at the centre and 1 at the surface. The integral converges at s = 1 as well. Let $G_i=A_i-B$ be the difference of the two, and write its values at the two ends as

@@25

$C_i$ is the difference at the centre and $S_i$ the difference at the surface. The signs of these two numbers decide whether there are stationary points.

**Lemma 2.**

1. $G_i$ is continuous and strictly decreasing on [0, 1]. The i-th axis carries a stationary point other than the centre if and only if $C_i>0>S_i$; there is then exactly one pair, symmetric about the centre.
2. If $l_i<l_j$, then $G_i<G_j$ on all of [0, 1].
3. For the longest axis $S_d\ge\frac{d-2}{2(d-1)}\ge0$, and $G_d>0$ on all of [0, 1). The longest axis carries no stationary point other than the centre.
4. $A_i(0)$ and $A_i(1)$ are strictly decreasing in each of the other semi-axes $l_j$ (j ≠ i). If at least one of the ratios $l_j/l_i$ (j ≠ i) tends to infinity, both tend to 0, whatever the other semi-axes do.
5. $C_1+\cdots+C_d=d-1$.

*Proof.* 1: The integrand of (11) does not increase with s, and B increases strictly, so $G_i$ decreases strictly. Continuity follows by dominated convergence, since the integrand of (11) is at most its value at s = 0. By (4) the gradient on the axis has the component $r\,G_i(r^2)$ along the axis and no component perpendicular to it. There is a root with 0 < s < 1 exactly when the signs at the two ends are positive and negative, and it is unique.

2: Compare the products inside the integrals (11) for $A_j$ and $A_i$. The ratios $l_m/l_j$ (m ≠ i, j) on the side of j are smaller than the ratios $l_m/l_i$ on the side of i. In the remaining factor the ratio is $l_i/l_j<1$ on the side of j and $l_j/l_i>1$ on the side of i. So for y > 0 the integrand of $A_j$ is the larger one.

3: For the longest axis all ratios $l_j/l_d$ are at most 1, so

@@26

Subtract 1/(d − 1). Since $G_d$ decreases strictly, $G_d(s)>S_d\ge0$ for s < 1.

4: The strict decrease can be read off from (11). All factors of the product in (11) are at most 1; keeping only the factor of j, we get $A_i(1)\le A_i(0)\le\frac d2\int_0^\infty(1+y)^{-\frac32}\bigl(1+\tfrac{l_j^2}{l_i^2}y\bigr)^{-\frac12}dy$. The right-hand side depends only on $l_j/l_i$, and by dominated convergence it tends to 0 as this ratio tends to infinity.

5: Put q = $re_i$ in (9), divide by r and let r → 0: this gives $A_i(0)=H(0)\,\mathbb E\,w_i^2=d\,\mathbb E\,w_i^2$. Since |w| = 1, the sum is d. ∎

**Theorem 2.** For an ellipsoid in d dimensions (d ≥ 2) whose semi-axes all have different lengths, the following hold.

1. The stationary points are the centre and one pair on each axis with $C_i>0>S_i$, and there are no others. The longest axis carries none besides the centre. So their number is odd and at most 2d − 1.
2. The labels of the axes with pairs form an unbroken run within 1, …, d − 1.
3. The pair on the i-th axis consists of nondegenerate saddles of index i. If two axes both carry pairs, the pair on the longer axis is farther from the centre.
4. The Hessian matrix at the centre is diag($C_1,\dots,C_d$). If $C_1>0$, the centre is a nondegenerate minimum. Otherwise it is a saddle (a degenerate saddle if some $C_j$ is 0). The index of the centre is the number of negative $C_j$. At most one $C_j$ is 0.
5. There is no maximum anywhere.

Here a degenerate saddle is a stationary point whose Hessian matrix has the eigenvalue 0 and from which the value goes down in some directions and up in others.

*Proof.* 1 follows from (10) and Lemma 2.

2: Let $i<j<m$, and let the i-th and m-th axes carry pairs. By part 2 of Lemma 2, $C_j>C_i>0$ and $S_j<S_m<0$. So the j-th axis carries a pair as well.

3: Let $s_i$ be the unique zero of $G_i$ in (0, 1), so that the pair lies at $q=\pm\sqrt{s_i}\,e_i$. Differentiate the gradient (4) on the axis. The second derivative along the axis is $2s_iG_i'(s_i)<0$ (for s < 1 we may differentiate inside (11) and (2), and $A_i'\le0<B'$). In a perpendicular direction j we have $q_j=0$, so

@@27

By (10) this is negative if $l_j<l_i$ and positive if $l_j>l_i$. The mixed second derivatives are 0. So the negative eigenvalues are the one along the axis and those of the i − 1 shorter axes, i in all. Since i < d, the direction of the longest axis is positive, and the point is a saddle. As for the distances, if $l_i<l_j$, then $G_j(s_i)>G_i(s_i)=0=G_j(s_j)$, and since $G_j$ decreases, $s_i<s_j$. In the original lengths, $l_i\sqrt{s_i}<l_j\sqrt{s_j}$.

4: Differentiate (4) at q = 0. By part 2 of Lemma 2, $C_1<\cdots<C_d$, so at most one of them is 0, and by part 3, $C_d>0$. If $C_1<0$, the centre is a saddle. If $C_i=0$, then on that axis

@@28

so the value decreases at fourth order there, and it increases on the longest axis. So the centre is a saddle when $C_1=0$ as well.

5: Both at the centre and at the pairs, the value increases in the direction of the longest axis. ∎

![](p7en_fig3_curves.pdf){width=100%}

**Figure 3.** An example in four dimensions, with semi-axes (0.94, 1, 1.07, 6.5). Solid lines: the distance term $A_i$. Dashed lines: the entropy term B, which is the same curve for every axis (only the rightmost panel has a different vertical scale). The crossings are at s ≈ 0.43, 0.60 and 0.76; the positions in Figure 1 are the square roots of these. Where the solid line crosses the dashed one from above there is a pair. On the longest axis they do not cross. In four dimensions the exponent in (11) is 1, so the solid lines are straight. The figure is approximate and is not used in the proofs.

## 5 All the numbers do occur

**Theorem 3.** Let d ≥ 2. For every unbroken run of numbers within 1, …, d − 1, and also for the empty case, there is an ellipsoid with all semi-axes different for which exactly the axes with these numbers carry pairs. In particular, each of the numbers 1, 3, 5, …, 2d − 1 of stationary points occurs.

*Proof.* By (11), the $C_i$ and $S_i$ of (12) are continuous in the semi-axes (equal lengths allowed).

*The empty case.* Let the first d − 1 semi-axes be 1 and the last one T, and let T grow. By part 4 of Lemma 2, $C_i\to-\frac1d$ for the first d − 1 axes, so for T large enough these are all negative. The signs do not change when the first d − 1 lengths are shifted slightly so as to become all different. Together with part 3 of Lemma 2, the centre is the only stationary point.

*The run from $i_1$ to $i_2$ ($1\le i_1\le i_2\le d-1$).* We first build a shape consisting of three groups. The length ε of the short group is fixed first, and T is moved afterwards. Since increasing T does not change the sign of the short group, it then remains only to adjust the signs of the middle group by means of T.

| Group | Numbers | Provisional length | Signs to be kept |
|:--------------|:-------------------------------|:--------------:|:----------------------|
| short group | before $i_1$ (may be empty) | ε | C < 0 (no pair) |
| middle group | from $i_1$ to $i_2$ | 1 | C > 0 > S (pair) |
| long group | after $i_2$ (never empty) | T | S > 0 (no pair) |

(i) If there is no short group, go on to (ii). If there is one, put T = 1 and let ε become small. For every axis of the short group, the ratio of an axis of the middle group to it is 1/ε, which tends to infinity. By part 4 of Lemma 2 there is an ε < 1 for which C < 0 on the whole short group. Fix it. When T increases, C on the short group decreases further, so this sign is kept.

(ii) Increase T from 1, and write C(T), S(T) for the values of the middle group. At T = 1 the middle group is the longest, so C(1) > S(1) ≥ 0. C(T) decreases strictly and tends to −1/d. So there is exactly one $T_0$ > 1 with C($T_0$) = 0.

(iii) There, since $G$ decreases strictly, S($T_0$) < C($T_0$) = 0. So if T is taken slightly smaller than $T_0$, then C(T) > 0 > S(T).

(iv) The long group is the longest. The ellipsoid is not a ball, so the inequality in part 3 of Lemma 2 is strict, and S > 0.

Now all the required strict inequalities hold. There are finitely many of them, and each depends continuously on the semi-axes; so they do not change when the lengths within the three groups are shifted slightly so as to become all different. With $i_1=1$ and $i_2=m$ the number is 2m + 1, which for m = d − 1 is 2d − 1. ∎

All the conditions used are strict inequalities. So each number occurs not just by accident for a single shape; it persists when the shape is changed slightly.

## 6 Semi-axes of equal length

Let the different lengths be $a_1<\cdots<a_M$, let $W_j$ be the space spanned by the axes of length $a_j$, and let $\nu_j$ be its dimension. Axes of the same length share $C_i$, $S_i$ and $G_i$, which we write as $C_{(j)}$, $S_{(j)}$ and $G_{(j)}$.

**Theorem 4.** The set of stationary points consists of the centre and, for each j with $C_{(j)}>0>S_{(j)}$, the sphere in $W_j$

@@29

(j is the number of the group). The longest group has none. The dimension of the sphere is $\nu_j-1$ (a pair of points if $\nu_j=1$, a circle if $\nu_j=2$). At each point of the sphere the kernel of the Hessian matrix is exactly the tangent space of the sphere, of dimension $\nu_j-1$; the matrix has $1+\nu_1+\cdots+\nu_{j-1}$ negative and $\nu_{j+1}+\cdots+\nu_M$ positive eigenvalues.

*Proof.* By (10) the nonzero coordinates of a stationary point belong to a single group. F does not change under orthogonal transformations within $W_j$, so it suffices to look at one axis, where Lemma 2 applies. For the types, take the point to $\sqrt{s_{(j)}}\,e_i$, where $l_i=a_j$, by an orthogonal transformation within $W_j$, and compute as in part 3 of Theorem 2. For every other axis $e_m$ in $W_j$ we have $c_m(q)-c_i(q)=0$, and these axes span the tangent space. The eigenvalue along the i-th axis is negative, and the signs for the other groups follow from (10). ∎

The type of the centre is as in part 4 of Theorem 2, and for the same reason, by parts 2 and 3 of Lemma 2. If there is a group with $C_{(j)}=0$, F decreases at fourth order in every direction of that group. (A group with $C_{(j)}<0$ counts $\nu_j$ times; at most one group has $C_{(j)}=0$.)

Whatever the multiplicities, the groups with stationary points other than the centre form an unbroken run when numbered from the shortest. Every run within 1, …, M − 1, which leaves out the longest group, does occur, and so does the empty case. The proof is that of part 2 of Theorem 2 and of Theorem 3, with the numbers of axes read as numbers of groups; the lengths within a group are kept equal, and the lengths are shifted group by group. For the shape (1, …, 1, T), for example, a whole sphere of dimension d − 2 is stationary when T lies in a certain range. For the ball there is only the centre, which is then a nondegenerate global minimum.

Spheres of dimension two or more appear first in four dimensions. For prolate spheroids in three dimensions, the corresponding set, when present, was a circle in the equatorial plane, strictly inside the body. In four dimensions, a set of stationary points in the form of the surface of a ball floats inside the ellipsoid.

## 7 Where the thresholds lie

How elongated is a shape with 2d − 1 points? Consider the shape with d − 1 semi-axes equal to 1 and a single one of length T ≥ 1. Let $T_S$ be the T at which S of the short axes is 0, and $T_C$ the T at which C is 0. For $T_S<T<T_C$ a whole sphere $S^{d-2}$ is stationary. If the d − 1 short semi-axes are then made very slightly different, the sphere comes undone into d − 1 pairs. Together with the centre these are 2d − 1 points. By part 4 of Lemma 2, S and C decrease strictly with T and tend to negative values. At T = 1 we have S ≥ 0, and always S < C. So $T_S$ and $T_C$ are uniquely determined, and $1\le T_S<T_C$. As T goes down to $T_S$, the relative radius of the sphere tends to 1; as T goes up to $T_C$, it tends to 0.

| Dimension d | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|:----------------------|-----:|-----:|-----:|-----:|-----:|-----:|-----:|
| $T_S$ (T with S = 0) | 1 | 2.414 | 4.422 | 6.850 | 9.627 | 12.709 | 16.068 |
| $T_C$ (T with C = 0) | 3 | 5.776 | 9.141 | 13.000 | 17.296 | 21.987 | 27.041 |

The values 1 and 3 for d = 2, and $T_S=1+\sqrt2$ for d = 3, were proved in the earlier paper. The others are approximate values from floating-point computation. These two numbers matter not only for shapes with a single long axis but for all shapes.

**Proposition 1.** If an ellipsoid with all semi-axes different has 2d − 1 stationary points, then

@@30

*Proof.* All axes except the longest carry pairs, so $S_{d-1}<0<C_1$. Lengthen $l_1,\dots,l_{d-2}$ to $l_{d-1}$: by part 4 of Lemma 2, $S_{d-1}$ does not increase, and it stays negative. This says that S < 0 for the shape with T = $l_d/l_{d-1}$, so T > $T_S$. In the same way, when $l_2,\dots,l_{d-1}$ are shortened to $l_1$, $C_1$ does not decrease, and it stays positive; so $l_d/l_1<T_C$. ∎

For d = 2 the condition is also sufficient. In three and more dimensions the converse fails. Take the shape with T = $T_S$ and shorten $l_1,\dots,l_{d-2}$ very slightly, each by a different factor. Then $S_{d-1}$ increases strictly and becomes positive, the semi-axes are all different, and $l_d/l_1<T_C$ still holds. If T is then increased by a very small amount, $S_{d-1}$ stays positive. Both inequalities are satisfied, but axis d − 1 carries no pair.

Taken together, the two inequalities say that the ratio of the longest semi-axis to any other lies in the range $T_S<l_d/l_j<T_C$ (j < d), and that $l_{d-1}/l_1<T_C/T_S$. The d − 1 axes other than the longest must be of roughly similar length.

How do these two numbers grow with the dimension?

**Theorem 5.** $T_S$ and $T_C$ increase strictly with the dimension d. As d → ∞,

@@31

*Proof.* In (11) for a short axis put x = 1/(1 + y). For κ > 0 let

@@32

(with $u=x^\kappa$). Then $A(0)=I_{d/2}(T)$ and $A(1)=\frac d{2(d-1)}I_{d-1}(T)$. So the equations for the thresholds become

@@33

*Increase.* For fixed T ≥ 1, $u^{1/\kappa}$ increases with κ and the denominator does not increase, so $I_\kappa(T)$ does not decrease. Because of the factor d in front, both left-hand sides of (13) increase strictly with d. They decrease strictly in T. So the roots increase strictly with d.

*Rate.* Fix α > 0 and let $T=\alpha d^{3/2}$, with κ = d − 1 for $T_S$ and κ = d/2 for $T_C$. With v = κ(1 − x),

@@34

Extend the integrand by 0 for v > κ. For κ ≥ 2 it is at most $e^{-v/2}/\sqrt v$, which is integrable on (0, ∞), and since $\kappa/T^2\to0$ it tends to $e^{-v}/\sqrt v$ for each v > 0. By dominated convergence the right-hand side tends to $\Gamma(\frac12)=\sqrt\pi$. So the left-hand sides of (13) tend to $\frac{\sqrt\pi}{2\alpha}$ and $\frac1\alpha\sqrt{\frac\pi2}$ respectively. Take α slightly below and slightly above the value for which the limit is 1: for d large enough the left-hand side is then above 1 and below 1. Since it decreases strictly in T, the root lies in between. ∎

Together with Proposition 1, this shows what a shape with 2d − 1 points looks like in high dimensions. The longest axis is longer than every other axis by a factor of the order of $d^{3/2}$. Moreover, among the remaining d − 1 axes the ratio of the longest to the shortest is less than $T_C/T_S$, and this bound tends to $\sqrt2$. It is a bundle of axes of similar length, from which a single one sticks out.

Suppose two shapes both have 2d − 1 stationary points. Can one be deformed little by little into the other while this number is kept? It always can.

**Theorem 6.** Order the semi-axes from the shortest to the longest and normalise the longest by $l_d=1$. The set $\mathcal M_d$ of all shapes whose semi-axes all have different lengths and which have 2d − 1 stationary points is homeomorphic to $\mathbb R^{d-1}$. In particular it is connected, and any two shapes in it can be deformed continuously into each other while the number 2d − 1 is kept. The same holds if the volume is fixed instead of the longest semi-axis.

*Proof.* The condition is that $C_i>0>S_i$ on every axis except the longest. By part 2 of Lemma 2, among these axes the smallest $C_i$ is $C_1$ and the largest $S_i$ is $S_{d-1}$, so the condition is the same as

@@35

By Proposition 1, $1/T_C<l_1\le l_{d-1}<1/T_S$ on $\mathcal M_d$. For d = 2, $\mathcal M_2$ is the interval (1/3, 1). From now on let d ≥ 3; then $T_S>1$, since $S=\frac{d-2}{2(d-1)}>0$ at T = 1.

*Coordinates.* Choose the length a of the shortest semi-axis with $1/T_C<a<1/T_S$, fix the relative positions $0=\eta_1<\eta_2<\cdots<\eta_{d-1}=1$ of the d − 1 short ones, and put

@@36

Here h is the difference in length between axis d − 1 and the shortest axis. Note that (11) depends only on the ratios $l_j/l_i$. When h increases, the ratios $l_j/l_1$ (1 < j < d) seen from the shortest axis increase, and $l_d/l_1$ does not change; so by part 4 of Lemma 2, $C_1$ decreases strictly. Seen from axis d − 1, the ratios are $\frac{a+h\eta_j}{a+h}$ (j < d − 1) and $\frac1{a+h}$ (j = d), and all of them decrease strictly with h; so by (11), $S_{d-1}$ increases strictly. Hence the smaller of $C_1$ and $-S_{d-1}$, which we call E, decreases strictly with h.

*A single threshold.* The shape with h = 0 is, after scaling, (1, …, 1, 1/a), and since $T_S<1/a<T_C$ we have E > 0 there. At $h=1/T_S-a$ we have $l_{d-1}=1/T_S$. If $l_1,\dots,l_{d-2}$ had this length too, $S_{d-1}$ would be 0; they are in fact shorter, so $S_{d-1}>0$ and E < 0. So there is exactly one h with E = 0, which we write $h^*(a,\eta)$. Condition (14) holds with all semi-axes different exactly for $0<h<h^*(a,\eta)$ (at h = 0 the semi-axes are not all different). Since the $C_i$ and $S_i$ of (12) are continuous in the semi-axes, E is jointly continuous in (a, η, h); as it is also strictly decreasing in h, $h^*$ is continuous. (Enclose the root between two values of h at which E has opposite signs. A small change of a and η does not change these signs, and the two values can be taken as close together as we like.)

*Homeomorphism.* Let Δ be the range of η. With $t=h/h^*(a,\eta)$, the triples (a, η, t) correspond one to one to the shapes in $\mathcal M_d$, continuously in both directions; the inverse is given by $a=l_1$, $h=l_{d-1}-l_1$, $\eta_i=(l_i-l_1)/h$ and $t=h/h^*(a,\eta)$. Hence

@@37

Here Δ is described by the d − 2 positive differences $\eta_{i+1}-\eta_i$, whose sum is 1, so it is homeomorphic to $\mathbb R^{d-3}$ (a single point for d = 3). The range of (a, η, t) is convex, so the segment joining the parameters (a, η, t) of two shapes gives a path of deformation. Finally, the rescaling $l\mapsto l/(l_1\cdots l_d)^{1/d}$ is a homeomorphism from the shapes with $l_d=1$ onto the shapes with normalised volume, and it does not change the number of stationary points. So the same holds when the volume is normalised. ∎

![](p7en_fig4_island.pdf){width=100%}

**Figure 4.** The map of shapes in three dimensions. Left: the map in terms of the ratios of the axes. Each point above the diagonal stands for one shape. The orange region is the island of shapes with the largest number, 5, of stationary points. The black line joins two shapes on the island by a path as in Theorem 6. Right: the same map redrawn in the scale of Theorem 7. All borders become straight, and the islands can be counted: one island with 5 points, two with 3 points, three with 1 point. The black dot labelled “corner” marks the same shape on the left and on the right; there the edges of the two islands with 3 points meet. For a shape on a border, the pair on the axis concerned is not counted. The left picture is approximate, from floating-point computation, and is not used in the proofs.

In three and more dimensions, only the largest number gives a single connected region. For the other numbers, too, the number of islands is known exactly.

**Theorem 7.** Let d ≥ 3 and 0 ≤ m ≤ d − 1. Normalise the longest semi-axis by $l_d=1$, and let X be the set of all shapes whose semi-axes all have different lengths. The set of all shapes in X with 2m + 1 stationary points has exactly d − m connected components, which we call islands. Each island is contractible, that is, it can be shrunk continuously to a point within itself. The same holds if the volume is fixed instead of the longest semi-axis.


| Dimension d | 1 point | 3 points | 5 points | 7 points | 9 points |
|:----------------|:---:|:---:|:---:|:---:|:---:|
| 3 | 3 | 2 | 1 | – | – |
| 4 | 4 | 3 | 2 | 1 | – |
| 5 | 5 | 4 | 3 | 2 | 1 |

The entries are the numbers of islands. From three dimensions on, with each new dimension the largest number of stationary points grows by two, and the number of islands with a given number of points grows by one. For d = 2 the shapes with 1 point are those with $0<l_1/l_2\le\frac13$ and the shapes with 3 points those with $\frac13<l_1/l_2<1$; each of the two sets is connected.

*Proof.* Put n = d − 1. We measure the lengths of the axes in a new scale in which the borders become straight.

*The two borders.* Take $\ell=(l_1,\dots,l_d)$ with all $l_j\ge0$, not all zero, and let M = max $l_j$. For r > 0 and for p = 1 or p = d/2 put

@@38

For $r=l_i$ the i-th factor of the product is $(1+y)^{-1/2}$. So by (11) and (12), $C_i=Q_1(l_i;\ell)-\frac1d$ and $S_i=Q_{d/2}(l_i;\ell)-\frac1{d-1}$. $Q_p$ increases strictly with r. Keeping only the factor of the longest axis gives an integrable bound, so by dominated convergence $Q_p$ is continuous in (r, ℓ) and tends to 0 as r → 0. At r = M every factor of the product is at least $(1+y)^{-1/2}$, so

@@39

The last inequality uses d ≥ 3. Hence there is exactly one length $\alpha=\alpha(\ell)$ with $Q_1(\alpha;\ell)=\frac1d$ and exactly one length $\beta=\beta(\ell)$ with $Q_{d/2}(\beta;\ell)=\frac1{d-1}$. Since $Q_{d/2}\le Q_1$ and $\frac1d<\frac1{d-1}$, we have 0 < α < β < M. So for shapes with all semi-axes different

@@40

The lengths α and β have three properties. First, $Q_p$ is continuous in (r, ℓ) and strictly increasing in r, so enclosing the roots from both sides shows that α and β are continuous in ℓ. Second, if no $l_j$ is made smaller and at least one is made larger, the product in (15) becomes smaller for every y > 0, so α and β increase strictly. Third, $Q_p(cr;c\ell)=Q_p(r;\ell)$ for c > 0, so α(cℓ) = cα(ℓ) and β(cℓ) = cβ(ℓ).

*The new scale.* For shapes with $l_d=1$ we have M = 1. Put on the interval [0, 1] of lengths a scale that takes the values 0, 1, 2, 3 at 0, α, β, 1 and is linear in between. Let $z_i$ be the reading of the length $l_i$ on this scale (i ≤ n). By (16) the i-th axis carries a pair exactly when $1<z_i<2$. Assigning $z=(z_1,\dots,z_n)$ to a shape gives a continuous map from X into $\Omega=\{0<z_1<\cdots<z_n<3\}$. Since α and β change from shape to shape, it has to be proved that this map is a homeomorphism.

Fix a point z of Ω. For $x\in[0,1]^n$ put, with α and β taken at ℓ = (x, 1),

@@41

The shape (x, 1) has the reading z exactly when $x=\Psi_z(x)$. $\Psi_z$ is continuous, and if no component of x is made smaller, no component of the value becomes smaller. The values always satisfy $0<\Psi_z(x)_1<\cdots<\Psi_z(x)_n<1$. Moreover, neighbouring cases agree at $z_i=1,2$, so the value of (17) is jointly continuous in (z, x).

*There is such a shape.* Start from x = 0 and apply $\Psi_z$ again and again. No component ever decreases, and none exceeds 1, so the sequence converges. By continuity the limit satisfies $x=\Psi_z(x)$.

*There is only one.* Suppose that two different points x and x′ satisfy the equation. All their components are positive. Exchanging them if necessary, we may assume λ = max $x_i/x'_i>1$. Each component of (x, 1) is at most the corresponding component of λ(x′, 1), and for the last one we have 1 < λ. Hence α(x, 1) < λα(x′, 1) and β(x, 1) < λβ(x′, 1). Putting these and 1 < λ into (17), we get $x_i<\lambda x'_i$ in each of the three cases. This contradicts the choice of λ as the largest ratio.

*The inverse is continuous.* Let a sequence of points z tend to a point of Ω. The corresponding x lie in the compact set $[0,1]^n$, and by the continuity of (17) the limit of any convergent subsequence solves $x=\Psi_z(x)$ for the limit z. Since there is only one solution, the whole sequence converges to it. So X and Ω are homeomorphic.

*Counting the islands.* Let k be the number of axes with reading at most 1. In the new scale the set of all shapes with 2m + 1 stationary points splits, for k = 0, 1, …, n − m, into the sets

@@42

Each $R_k$ is nonempty, and it is convex, since it is given by linear inequalities only; so it is connected and contractible. Let points of $R_k$ approach a shape that also has 2m + 1 points. The first k readings stay at most 1 and the last n − k − m stay at least 2; since the number does not change, all m readings in between stay between 1 and 2. So $R_k$ is closed within the whole set. As there are finitely many of these sets, each is open as well. Hence the connected components are exactly these n − m + 1 = d − m sets. For fixed volume, argue as in Theorem 6. ∎

For m = d − 1 the island is $1<z_1<\cdots<z_{d-1}<2$; this is the island of Theorem 6. This scale, too, shows that it is homeomorphic to $\mathbb R^{d-1}$.

**How the islands meet.** The same scale also shows how the islands meet. Within the set X of all shapes, the edges of two islands with the same number of points meet only if m ≥ 1 and their values of k differ by exactly one. Since $R_k$ is convex, including its edges within Ω relaxes its condition on the m readings in between to $1\le z_i\le2$. To satisfy the conditions for both k and k′ (k < k′), all of $z_{k+1},\dots,z_{k'}$ must be 1; but the readings are all different, so k′ = k + 1. In the same way $z_{k+m+1}=2$. The other readings can be chosen freely, so in this case the edges do meet. For m = 0 the reading of one and the same axis would have to be at most 1 and at least 2, which is impossible. For a shape where the edges meet, $C_{k+1}=0$, so that pair has shrunk to the centre, and $S_{k+m+1}=0$, so that pair has reached the surface. Neither lies in the open interior away from the centre. The shape has 2m − 1 stationary points and belongs to neither island. In three dimensions this is the single point $(z_1,z_2)=(1,2)$; the ratios of the axes are approximately (0.2156, 0.3487).

**One way to the ball.** Start from a shape on the island of the largest number and move all readings towards 3 at the same rate: $z_i(t)=(1-t)z_i+3t$ for 0 ≤ t < 1. For $z_i\ge2$, (17) gives $z_i-2\le l_i<1$, so the shape tends to the ball as t → 1. The longer axes pass the reading 2 first. So on this way the pairs leave through the surface one after another, those on the longer axes first.

**What is the same on every way.** On other ways a pair on a shorter axis may disappear earlier. Nevertheless, on every continuous way to the ball that starts on the island of the largest number and stays in X, the pairs disappear for the last time in the same order, from the longer axes to the shorter. Let $t_i^*=\sup\{t:1<z_i(t)<2\}$ be the last time at which the i-th axis carries a pair; then $t_{d-1}^*<t_{d-2}^*<\cdots<t_1^*$. Near the ball $S_i>0$, so all readings are greater than 2. So $t_i^*$ is the last time at which $z_i=2$, and after it $z_i$ is greater than 2. Since always $z_i<z_{i+1}$, at the time $t_{i+1}^*$ the reading $z_i$ is still less than 2; hence $t_i^*$ is later. A pair that has shrunk to the centre earlier must reappear on the way, because its reading has to pass between 1 and 2 to get from at most 1 to above 2.

## 8 Relation to earlier work

To the author's knowledge, no earlier work has been found that counts the stationary points of this quantity for ellipsoids in four or more dimensions. The search was limited, and this is not a claim that none exists. Two and three dimensions were treated in the earlier paper [1]. The function −log cos θ, the cone volume measure, and the relation to the entropy of convex bodies were discussed there as well.

**Casting shadows.** The method of writing the logarithm of the distance as a superposition of logarithms on single lines, and of using the distribution of the shadow of an ellipse, does not originate in this paper. Carrillo and Shu used it to study anisotropic interaction energies in the plane [2]. The same authors also studied axisymmetric interactions of power type in three dimensions [3]. See also the survey by Mora [4].

**Potentials of ellipsoids.** With σ = 1/τ and the original coordinates p, formula (3) contains $1-x_\tau=1-\sum_jp_j^2/(l_j^2+\sigma)$. This is the form that appears in the old formulas for the gravitational potential of an ellipsoid. Ferrers [5] obtained formulas of the same form for ellipsoids of variable density. For the Newtonian potential of homogeneous ellipsoids in general dimension see Di Fratta [6]. A formula equal to (3) for the logarithmic case may already have been written down somewhere. This paper uses it as a tool in the proof and does not claim it as a new formula.

**Rank of the axis and index.** When all semi-axes are different, the quadratic form $\sum_jl_j^2\xi_j^2$ on the sphere has as its stationary points the d pairs of end points of the axes, and the pair on the i-th axis has index i − 1. This is a classical example. The pairs in this paper have index i: to the i − 1 directions along the sphere, one along the axis is added. Here, however, the longest axis carries no pair, and the other axes may or may not carry one, depending on the shape.

To the author's knowledge, what this paper adds is the determination, in every dimension, of the places, the number and the types of the stationary points of the quantity from which the relative entropy is subtracted.

## 9 Scope and open problems

**What is shown.** In every dimension from two upwards, for the mean of −log cos θ weighted by cone volume: the places of the stationary points, the upper bound for their number and its attainment, and their types, when all semi-axes are different; the whole set of stationary points and their types, when equal semi-axes are allowed; a necessary condition for 2d − 1 points, and the growth of the thresholds with the dimension; when all semi-axes are different, the connectedness of the set of all shapes with 2d − 1 points, and, in three and more dimensions, the fact that the shapes with 2m + 1 points form exactly d − m islands.

**What is not shown.**

- *Convex bodies other than ellipsoids.* The proof uses the fact that the relative entropy term depends only on |q|, and does not carry over as it stands.
- *The angle measured by θ².* Four and more dimensions have not been examined. In three dimensions, for the range of shapes covered by paper [7], the possible numbers and the axes on which pairs appear are the same as for −log cos θ. But the proof there used a computer, and for one and the same shape the numbers can differ [1]. Why they have so much in common is not yet known.
- *The map of shapes.* When all semi-axes are different, Theorem 2 and Lemma 2 give the exact test (14) for 2d − 1 points, and Theorem 6 describes the set of these shapes. The simpler bounds of Proposition 1 on the ratios are sufficient only for d = 2. The number of the islands for the other numbers of points, and how they are connected, is given by Theorem 7. But how large the individual islands are on the map of the ratios, and how their edges are curved, is not described here.

**Next problems.**

1. What is the flow between the stationary points like when the angle is measured by the logarithm?
2. Let an ellipsoid approach the ball with its volume kept fixed. Within the island of the largest number, the shape can be changed while the number is kept (Theorem 6). In three and more dimensions the centre is the only stationary point near the ball, so on the way to the ball one has to leave the island. (In the plane a pair always persists until the circle is reached.) On a way from the island of the largest number to the ball, as long as the semi-axes stay different, the pairs disappear for the last time always from the longer axes to the shorter (Section 7). If the change of the shape is governed by a natural rule, such as the gradient of an energy, can a pair disappear on the way and reappear?
3. How large a part of the map of shapes does each island take up, and how does this change with the dimension?

## Process and AI disclosure

This research was carried out by one author and several AI systems with separate roles. The author posed the question, decided to raise the dimension, chose the route of the proof and decided which results to adopt; the author is responsible for the content. Design, checking and audit were assigned to AIs in separate conversations. The author calls this way of working the AI-I-AI Verification Cycle.

- **Design** (ChatGPT Codex, GPT-6.3 Astra, OpenAI): the first complete proof. Casting the distance term onto a single line (the first and second steps of Section 3) and the construction that realises every run (Section 5) are due to it.
- **Checking** (Claude Code, Claude Opus 5.6, Anthropic): independent check of the design document. Before opening it, this role derived its own answer from the definitions alone and recorded it. Formula (3) was in that answer.
- **Audit** (Claude, Claude Opus 5.6, Anthropic): trial computations, audit of the design, merging of the two proofs into one, and drafting of this manuscript.
- **Literature** (Perplexity): search for earlier work.

The three roles arrived at the same 2d − 1 by different routes. The proof of the design role used three separate formulas for the directions, for the axes, and for the order of the axes. Formula (3) of the checking role did all three at once, and the text is built on it. The audit role also wrote the manuscript, so the audit is not independent of the manuscript. Version 0.2 of the Japanese draft was read separately by the checking role and the design role. Since formula (3) is the checking role's own, the design role verified its proof line by line.

Proposition 1 and Theorems 5, 6 and 7 were added in later versions of the draft. Proposition 1 goes back to a remark of the checking role and was verified by the audit role. For Theorem 5, the checking role computed the limits and conjectured them, and the design role found them separately and proved them. The audit role also wrote another proof, but the text uses the design role's proof, which shows the increase as well. That proof was verified line by line by the checking role. Theorem 6 was found and proved by the design role when reading the English version, and verified by the audit role and, line by line, by the checking role. Theorem 7 was reached in two steps. When drawing the left part of Figure 4, the audit role noticed, and proved, that for the other numbers there are at least d − m parts; the checking role verified this proof line by line and remade the figure with its own code. Then the design role, on rereading the English version, found the scale in which the borders become straight and proved that there are exactly d − m. The proof in the text is this one. It was verified by the audit role and, line by line, by the checking role. In doing so the checking role noticed, and proved, that on every way to the ball the pairs disappear for the last time in the same order. The content of the earlier work and the bibliographic data were examined by the audit role. The draft was also read by Muse (Meta), Gemini (Google) and Copilot (Microsoft), which took no part in the design or the writing, and their comments were taken into account. Version 0.22 was also read by ChatGPT (OpenAI), which recomputed the numerical values and pointed out a defect in the lettering of the Japanese figures and some places where the wording was incomplete. The remark that the axes other than the longest must be of similar length (Section 7) was made separately by Gemini and by the checking role. The paper has not been externally refereed. ENGLISHNOTE

AI systems are not authors.

## Data and code

Repository: <https://github.com/cotaxxxx/bg-triaxial-family>

| Item | commit |
|:-------------------------------|:---------------------------------------------|
| design (first proof) | `628af80109d83c6be090424823e3d9028fec8ced` |
| answer of the checking role, recorded before opening the design | `1aab77769a1b0157c535f908c2d026bc6481e0d4` |
| independent check of the design | `368cac5ce33aeeb13280b8ed0911f55bb7f46a37` |
| review of draft v0.2 by the checking role | `ef7cd080509eff2742d3a48973e0741e9a346725` |
| review of draft v0.2 by the design role, with the proof of Theorem 5 | `a3b73b8b3a1e3f807ee887f002d848b87122d13f` |
| review of Section 7 of draft v0.4 by the checking role | `a7337933590bf48bdcb55a953069d19164366329` |
| review of the English version by the design role, with the proof of Theorem 6 | `be7910b5dcf443d945a83b61573063297d754942` |
| check of Theorem 6 and the English version by the checking role | `b43a4aaab8ff2ce33803b5207344eb5c79aac498` |
| check of the lower bound for the number of islands and of the left part of Figure 4 by the checking role | `2beab761f17547105bb10baf7db4152c0bbad856` |
| proof of Theorem 7 by the design role, as received | `43e8f86312be159af2d118f9919f4bf42057efd9` |
| check of Theorem 7 by the checking role | `9c49a812b2e2a40130ce371fd98a0eed90a05c9d` |

No computer calculation is used in the proofs. Only the figures and the approximate values come from floating-point computation.

## Acknowledgements

Paul Richard Halmos put the way to read mathematics in a few words: "Don't just read it; fight it!" [8]. He asked the reader to raise questions, look for examples and find proofs of one's own, and to be suspicious about hypotheses, converses, special cases and degenerate cases. This paper has tried to answer such questions one by one.

- What about the special cases? In the plane and in three dimensions we are back at the results of the earlier paper. For the ball only the centre remains.
- What about the degenerate cases? If a group of axes of equal length carries a stationary point other than the centre, the whole sphere through it within that group is stationary (Section 6).
- Does the converse hold? An axis carries a pair if and only if the signs at the two ends are positive and negative (Lemma 2). The upper bound 2d − 1 is attained (Theorem 3).
- Where were the hypotheses used? That the body is an ellipsoid was used where the entropy term depends only on the relative displacement, and where the distance term is brought into a single formula (Lemma 1, Theorem 1). What happens without this hypothesis is an open problem (Section 9).

\begin{flushright}
Experimental Engineer\\
DAYBREAK project\\
Katsushi Furuta
\end{flushright}
