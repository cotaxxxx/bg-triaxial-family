
## 6 Semi-axes of equal length, and the plane

**Semi-axes of equal length.** Suppose there are M different lengths, with M ≥ 2 and d ≥ 3. Axes of equal length share the same $C_i$, $S_i$ and $A_i$. By [1], the stationary points are the centre and one sphere for each length with $C>0>S$. The sphere lies in the space spanned by the axes of that length, and its radius, measured as a fraction, is $\sqrt{s_i}$. It is a pair if there is one axis of that length, and a circle if there are two. Along the way back equal lengths stay equal (Theorem 1).

Proposition 1 holds also when some axes have equal length. So Theorem 2 holds as it stands for each group except the longest, with "pair" replaced by "sphere". Theorem 3 also holds, with n = M − 1 and with the differences taken between groups. For example, in a prolate (long, thin) spheroid in three dimensions, a circle perpendicular to the longest axis is born exactly once and leaves exactly once.

**The plane.** For d = 2 things are different. In this case the solution can be written down completely.

**Theorem 4.** Let d = 2 and $R=l_2/l_1=e^D>1$. The way back is

@@36.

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

@@37.

On H it is smooth, symmetric and strictly convex, with its minimum only at the ball. The components of its gradient are $\psi_i=\frac1d-e^{-\lambda a_i}/\sum_je^{-\lambda a_j}$, larger for longer axes. If the shortest axis is unique, then as λ → ∞ the direction $-\psi$ in which the shape moves tends to $(1-\frac1d,-\frac1d,\dots,-\frac1d)$. Only the shortest axis grows, and the differences between the logarithms of the other axes hardly change.

Fix an axis i with 1 < i < d. Take two shapes whose semi-axes all have different lengths, one with $S_i=0$ and one with $C_i=0$; such shapes exist by Theorem 2. In (8) replace g by ψ, and take s = 1 for the first shape and s = 0 for the second. As λ → ∞, $\psi_1-\psi_i\to-1$ and $\psi_j-\psi_i\to0$ for the other j, so for both shapes the right-hand side tends to $-w_1<0$ (the value of $w_1$ depends on the shape and on s). So we can choose one large λ for which $\dot S_i<0$ at the first shape and $\dot C_i<0$ at the second.

Take ε > 0 small enough and put $\Psi=\Psi_\lambda+\varepsilon\Phi$. The two inequalities still hold at the two shapes. The function Φ is strictly convex on H: for the Hessian matrix in the proof of Theorem 1, $x^{\mathsf T}(\mathrm{diag}(p)-pp^{\mathsf T})x$ is the variance of the $x_i$ with weights p, which is 0 only when all components are equal, and on H this means x = 0. So Ψ, too, is smooth, symmetric and strictly convex, with its minimum only at the ball. The gradient $\psi+\varepsilon g$ is also larger for longer axes, and bounded, so the proofs of part 1 and of the first half of part 2 of Theorem 1 apply as they stand. Every shape returns to the ball, and the difference of the logarithms of any two unequal semi-axes keeps shrinking.

*(a)* Consider the path that passes through the first shape at time 0. Since $S_i=0$ and $\dot S_i<0$, we have $S_i>0$ just before and $S_i<0$ just after. As $C_i>S_i$, we have $C_i>0$ near time 0, so there is no pair just before and there is one just after. The pair comes in from the surface.

We check that this is the return of a pair that had left before. As one goes back into the past, the difference $D_i$ increases, and by (7) its rate of increase is always at least $\varepsilon\,c_\delta$ (δ being the value of $D_i$ at time 0). So $D_i$ grows without bound, and sufficiently far in the past both $C_i$ and $S_i$ are negative. Let τ be the right end of the longest interval of times, reaching back into the infinite past, on which $S_i<0$. Just before time 0 we had $S_i>0$, so τ < 0 and $S_i(\tau)=0$. Since $C_i(\tau)>0$, there was a pair just before τ, and at τ it reached the surface and vanished. Later, just before time 0, there is no pair, and at time 0 the pair returns from the surface.

*(b)* Consider the path that passes through the second shape at time 0. We first show that $S_i<0$ for all t ≤ 0. As one goes back into the past, all differences between the logarithms of the semi-axes increase, so for t ≤ 0 the ratios $r_j=l_j/l_i$ of the longer axes (j > i) are at least their values $r_j(0)$ at time 0. In (1) with s = 1, replace the factors of the shorter axes by 1 and the ratios of the longer axes by their values at time 0:

@@38.

There are i − 1 shorter axes, at most d − 2, and their ratios are less than 1. So $(1+y)^{-\frac{d+1}2}\le(1+y)^{-\frac32}\prod_{j<i}(1+r_j(0)^2y)^{-\frac12}$, and the right-hand side is at most the value $A_i(0)=\frac1d$ at time 0. Hence $S_i\le\frac1d-\frac1{d-1}<0$.

So for t ≤ 0 there is a pair if and only if $C_i>0$. As in (a), $C_i<0$ sufficiently far in the past. On the other hand $C_i=0$ and $\dot C_i<0$ at time 0, so $C_i>0$ just before. Let τ be the last time before time 0 at which $C_i\le0$. The pair is born at the centre at τ, persists without interruption, and at time 0 turns back to the centre and vanishes; for the root of $A_i(s)=B(s)$ tends to 0 at both times.

*Proof of 2.* Write $\hat g=\psi+\varepsilon g$. Both g and $\hat g$ have sum 0 and are larger for longer axes, so for every shape other than the ball

@@39.

The symmetric linear map on H

@@40

satisfies $Eg=\hat g$ and is positive definite. Indeed, for x ≠ 0 both terms of $x^{\mathsf T}Ex=\frac{(\hat g\cdot x)^2}{g\cdot\hat g}+\Bigl(|x|^2-\frac{(g\cdot x)^2}{|g|^2}\Bigr)$ are at least 0. The second is 0 only when x is a multiple of g, and then the first is positive. Take small neighbourhoods of the two shapes above that avoid the ball and the shapes with equal semi-axes. Choose a smooth symmetric function 0 ≤ χ ≤ 1 that is 1 near the two shapes and their images under permutations, and 0 outside the neighbourhoods and their images. Let the inverse of the metric be $(1-\chi)I+\chi E$ on the neighbourhoods and their images, and I elsewhere. The gradient of Φ in this metric is $(1-\chi)g+\chi\hat g$. At the two shapes it is $\hat g$, so $\dot S_i<0$ at the first and $\dot C_i<0$ at the second. The components are always larger for longer axes, and the rate at which $D_i$ increases into the past is always at least $\min(1,\varepsilon)\,c_\delta$, so the rest is the same as for part 1. To show $S_i<0$ in (b) we used only that $C_i=0$ at time 0 and that the differences between the logarithms of the semi-axes keep shrinking. ∎

Neither rule of Theorem 5 looks unnatural. They are symmetric and smooth, the difference of the logarithms of any two unequal semi-axes keeps shrinking, and every shape returns to the ball. Even so, a pair that has left returns from the surface, and a pair that has been born turns back to the centre. The words "exactly once" in Theorem 2 express a property of the rule, for births and for exits alike.

\begin{center}\includegraphics[width=0.8\linewidth]{wb_en_fig3_map.pdf}\end{center}

**Figure 4.** Ways back on the map of shapes in three dimensions. The map is that of Theorem 7 of [1]; one point stands for one shape. The scale takes the length of a semi-axis, with the longest as 1, and assigns 0 to length 0, 1 to the threshold of birth, 2 to the threshold of exit and 3 to the length of the longest axis, with linear functions in between. When the scale passes 1 upwards, the pair on that axis is born at the centre; when it passes 2 upwards, the pair leaves through the surface. The colours give the number of stationary points: orange 5, blue 3, grey 1. Left: the way back of this paper. No line crosses any threshold more than once. Right: an example with a changed rule, (a) of Theorem 5 in three dimensions with λ = 10 and ε = 0.02, starting from a shape with semi-axes in the ratio of about $1:9.6\times10^{19}:4.9\times10^{20}$. The pair on the middle axis leaves at the point marked (i), returns from the surface at (ii), and leaves again at (iii). The figure is an illustration and is not used in the proofs.

**A family of rules without return.** Is the rule of this paper, then, the only one without return? It is not. For a number ρ ≥ 0 put

@@41.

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

@@42.

Since $|L^{-1}\zeta|=1/|L\xi|$, the relative entropy of the biased distribution with respect to the uniform one is $\mathbb E\log f(\zeta)=d\,\langle\log|L\xi|\rangle-\log(l_1\cdots l_d)$. Conversely, the relative entropy of the uniform distribution with respect to the biased one is $-\langle\log f(\xi)\rangle=d\,\langle\log|L^{-1}\xi|\rangle+\log(l_1\cdots l_d)$. Their sum is exactly dΦ. In other words, dΦ is the symmetrised relative entropy of the two distributions. The way back is the path along which this bias decreases fastest when shapes are measured by the logarithms of the semi-axes. On shapes normalised so that the product of the semi-axes is 1, $d\,\Phi_\rho$ (Theorem 6) is the sum of the two relative entropies in the proportion 1 : ρ, and ρ = 0 corresponds to one of them alone. Moreover, with this normalisation the second term of (3) has the same form as the function that is minimised in maximum likelihood estimation for the angular central Gaussian distribution [6] and in Tyler's estimation of the shape of scatter [7]. That the relative entropy of angular central Gaussian distributions can be written as the mean of the logarithm of a quadratic form is found also in Habib Zadeh and Hosseini [19].

Both terms of Φ are convex functions of a well-known kind. Auderset, Mazza and Ruh [17] studied maximum likelihood estimation for the angular central Gaussian distribution as a whole, using convexity on the space of positive definite symmetric matrices of fixed volume (Appendix B). The same authors state in [18] that the negative log-likelihood, the function to be minimised, is a Busemann function of this symmetric space. The two terms of Φ correspond to this function with the uniform distribution on the sphere as data and with the matrices $L^2$ and $L^{-2}$. From this point of view it is natural that Φ is convex and that its gradient flow tends to the ball, its only minimum. We proved Theorem 1 directly because later proofs use the formula for the rate and the estimate (7) of the differences between axes. The main result of this paper is not the return to the ball but the life of the pairs on the way.

Φ can also be read as a quantity of products of matrices. Insert independent uniform rotations $O_1,O_2,\dots$ between copies of L and form the product $LO_n\cdots LO_1$. Fix a nonzero vector in advance. Its direction is mixed uniformly at every step, so the increments of the logarithm of its length are independent, identically distributed and bounded. Hence, with probability 1, their mean tends to ⟨log|Lξ|⟩ per step. Applying this to the d unit vectors along the coordinate axes at once shows that the norm of the product grows at the same rate (the norm is at most $\sqrt d$ times the largest stretching of these d vectors). So this is the largest Lyapunov exponent (for the computation in this case see Cohen–Newman [16]; for the general theory, [8]). Since $(LO)^{-\mathsf T}=L^{-1}O$, taking inverse transposes shows that the smallest Lyapunov exponent is −⟨log|$L^{-1}$ξ|⟩. So Φ is the difference between the largest and the smallest Lyapunov exponent.

**Demagnetizing factors.** The share $\bar\pi_i$ on the side of the reciprocals is a quantity long known in the theory of magnets. Replacing $l_j$ by $l_j^{-1}$ in (6) and rearranging,

@@43.

In three dimensions this is the demagnetizing factor of a uniformly magnetised ellipsoid along the i-th axis (in units in which the sum is 1) [9]. For d ≥ 3, write $\mathcal N$ for the Newtonian potential of a uniform ellipsoid Ω in the convention of [4]. Then inside Ω

@@44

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

@@45.

If g in (8) is replaced by $g^{(\rho)}$, then $\dot C_i$ has the same sign as $\sum_jw_j(\pi_j-\pi_i)-\rho M$. So it is enough to find one small r for which M > 0.

Let r → 0 and write $\ell=r^2\log\frac1{r^2}$. The integrand of $W_1$ for a short axis is at most $r^2y$ for 0 ≤ y ≤ 1 and at most $\frac1{Ry^2}$ for $y\ge r^{-2}$; these two contributions are $O(r^2)$. For 1 ≤ y ≤ $r^{-2}$ the integrand is $\frac{r^2}{Ry}\bigl(1+O(\frac1y+r^2y)\bigr)$, and the contribution of the error is again $O(r^2)$. So $W_1=\frac{\ell}{R(r)}+O(r^2)$. Both $W_i$ and $W_d$ tend to positive values. From $\sum_j\bar\pi_j=1$,

@@46.

Here $\bar\pi_i$ is

@@47,

and $\bar\pi_d$ is the same with the integrand multiplied by $\frac{1+u}{R^2+u}$.

*d ≥ 5.* The substitution $u=r^2v$ shows that $\bar\pi_i$ and $\bar\pi_d$ are $O(r^2)$, so $W_iM=\frac{\ell}{R(r)}+O(r^2)$.

*d = 4.* Both integrands are $\frac{r^2}{r^2+u}$ times a bounded function that can be expanded to first order near u = 0 and is $O(u^{-2})$ far away. Its values at u = 0 are 1 and $\frac1{R^2}$, so $\bar\pi_i=\frac{\ell}2+O(r^2)$ and $\bar\pi_d=\frac{\ell}{2R(r)^2}+O(r^2)$. By the computation in the proof of Lemma 2, $W_d\to\frac{2R_0}{(1+R_0)^2}$. Hence

@@48.

In either case M > 0 if r is small enough. Fix such an r and take ρ large; then $\dot C_i<0$ at this shape. Shift the lengths of the short axes slightly and adjust R again so that $C_i=0$; the inequality persists, so it holds for a shape whose semi-axes all have different lengths. On the paths of $\Phi_\rho$, too, the differences between the logarithms of the semi-axes keep shrinking, and $D_i$ grows without bound into the past (proof of Theorem 6). So the proof of (b) of Theorem 5 applies as it stands. ∎

## Appendix B. Why shapes are measured by the logarithms of the semi-axes

Fix the centre and the volume, and consider ellipsoids whose axes may also turn. Represent them as $\{x:x^{\mathsf T}Q^{-1}x\le1\}$ with positive definite symmetric matrices Q (det Q = 1); for shapes with aligned axes $Q=L^2$. The set of all these is the symmetric space SL(d)/SO(d). A Riemannian metric (an inner product at each point) that does not change under any volume-preserving linear map is unique on it up to a positive constant factor, and it is

@@49.

On the shapes with aligned axes this becomes $\sum_ida_i^2$.

A shape with aligned axes does not change when the coordinate axes are reflected one at a time. Neither Φ nor the metric above changes under these reflections, so neither does the gradient. Hence, even if the gradient is taken on the whole space, it has no component that turns the axes. In other words, the way back is also the gradient flow, with respect to the natural metric, on the space of all ellipsoids with their directions included.

## Process and AI disclosure

This research was carried out by one author and several AI systems with separate roles. The author posed the question, chose the subject of the return to the ball and the title, and decided which results to adopt; the author is responsible for the content. Design, checking and audit were assigned to AIs in separate conversations. The author calls this way of working the AI-I-AI Verification Cycle.

- **Design** (ChatGPT Codex, GPT-6.3 Astra, OpenAI): the proof in all dimensions. Proposition 1 and its proof, the counting of the orders and their realisation, and the original three-dimensional examples in which a pair returns from the surface when the function or the metric is changed are due to it.
- **Checking** (Claude Code, Claude Opus 5.6, Anthropic): before opening the design document (according to its own statement), this role derived its own answer from the definitions alone and recorded it. It then checked the design document line by line. This role was carried out in two conversations: the first covers the answer, the check of the design and the reading of draft v0.2, the second the later checks of drafts v0.3 and v0.6.
- **Audit** (Claude, Claude Opus 5.6, Anthropic): trial computations, request texts, audit of the design, drafting of this manuscript, and figures.
- **Literature** (Perplexity): search for earlier work. The audit role checked the bibliographic data against registries. The passages cited were read directly in the originals for [4], [5] and [13]; the checking role read the arXiv versions. For [15] and [18] the audit role checked them through automatic summaries of the arXiv versions. After draft v0.13 the audit role searched again with other words and added [17]–[19]. The other references were checked only as far as their abstracts or their descriptions in other works.
- **Outside readers** (Gemini, Google; Copilot, Microsoft): Gemini read draft v0.12 throughout and reported that it had found no errors. Copilot read draft v0.15 and reported that it had found no concrete errors, but that it could not guarantee correctness because it had not rederived all the proofs. Both pointed out places where more explanation was needed, and it was added.

Before opening the design, the checking role and the audit role had separately arrived at the "easy case" of Section 4. For the remaining case, axes that cross a threshold while they shrink, neither had found a proof; both had only numerical indications. It was the design role that proved it. Proposition 2 and Theorem 6 were added and proved by the design role after reading version 0.2 of the draft, and were verified by the audit role and the checking role. After reading version 0.7, the design role strengthened Proposition 2 to a necessary and sufficient condition, and the audit role verified this. The proof in all dimensions that "different paths appear" in Theorem 6 is due to the checking role. The end of Section 4 in version 0.2 contained an error about signs near the ball: the audit role had dropped one of the conditions in the design document. The design role and the checking role each gave a counterexample, and it was corrected. The audit role also wrote the manuscript, so the audit is not independent of the manuscript. A Claude (Anthropic) in another conversation also read version 0.7 and proposed the explanation of the metric and the extension of Theorem 5 to all dimensions and to the side of the centre. It also read version 0.9, found one gap in the proof of (b) of Theorem 5, and supplied both the way to close it and Proposition 3. The audit role recomputed these by hand. The same conversation also checked the strengthened Proposition 2, which it had not proposed: it proved the part on the sign by another route and checked the proof in the manuscript line by line. It had, however, read this proof in an earlier version. The design role, which had not proposed this extension or Proposition 3, also checked Theorem 5, Proposition 3 and the account of the metric (now Appendix B) line by line, supported the conclusions, and pointed out shortcomings in the definitions of words and in the way the estimates were written. These, too, were corrected. All these are internal checks, and we do not count them as external refereeing. The paper has not been externally refereed. ENGLISHNOTE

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
