---
title: "With Gravity, It Does Not Stop at a Smooth Boundary"
subtitle: "Research Note 01: How the Balance Points of Gravity and Spin Pass through the Surface when the Shape Changes"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "Draft for checking · 30 December 2026 · unpublished"
---

**This document is a research note based on computation. Proofs are left to specialists. It has not been peer reviewed.**

## What was found

Around a rotating body such as an asteroid there are places where gravity and the centrifugal force balance exactly. Flatten or stretch the body without changing its volume, its mass or its rate of spin: a balance point approaches the surface from outside and at some moment reaches it. What happens then?

1. **If the surface is smooth, it does not stop.** In the earlier paper [1], the balance points of a quantity made from angles stopped at the moment when they passed through the surface. With real gravity they did not stop for any of the smooth bodies that we examined.
2. **If the tip is pointed, it stops even with gravity.** For a body whose tips are cones, the balance point became slower the closer it came to the tip, and its speed approached 0.
3. **The distribution of mass decides what happens next.** If the body is denser towards the centre, the balance point passes through the surface and goes gradually to the centre. If it is denser towards the outside, another balance point, born at the centre, comes up from inside, and the two meet at the surface and vanish. A uniform ellipsoid is the borderline between the two: at one particular shape the whole interior, from end to end, balances at once, and immediately afterwards only the centre is left.

![](note01_en_fig0_sections.png){width=100%}

**Figure 1.** Flattening a rotating body (the broken line is the spin axis, the cross is the centre). The coloured dots are the balance points. If the body is centre-heavy, they pass through the surface and go inside. If it is uniform, there is one shape for which everything inside on the equatorial plane balances (thick line); flattened further, only the centre is left. If it is surface-heavy, a point coming up from inside meets the outer point at the surface and both vanish. The degrees of flattening were chosen so that the stages can be seen.

![](note01_en_fig1_types.png){width=100%}

**Figure 2.** The equatorial plane of a flattened ball. From left to right: centre-heavy, uniform, surface-heavy. Above: how "gravity ÷ centrifugal force" depends on the position. The numbers are "long radius ÷ short radius"; the flatter the body, the lower the curve. The balance points (black dots) are where a curve crosses the broken line at height 1. Below: the position of the balance points as the ball is flattened. The thick line in the middle panel means that all of it balances at once (R ≈ 3.875, rounded to 3.9 in the figure). The vertical dotted line below it means the same.

## 1 Question and setting

The earlier paper [1] studied a quantity of angles, obtained by looking around at an ellipsoid from a point. The quantity splits into a force that pulls and a force that pushes. When a ball is flattened, the places where the two balance come from outside, stop for an instant at the surface, and go inside.

Anyone who reads that paper will probably ask the next question: what if the gravity were real? This note answers the question by computation. The pulling force is the gravity of the body, and the pushing force is the centrifugal force of its spin.

We look with eyes that rotate with the body. We take an axis of symmetry perpendicular to the spin axis and look only at its positive side. Let x be the distance from the centre and a the distance from the centre to the surface, and measure the position by s = x/a (the surface is 1). Let g(x) be the strength of gravity towards the centre (negative if it points outwards) and ω the angular velocity of the spin. The condition for balance is g(x) = ω²x, that is,

$$
h(s)=\omega^2,\qquad h=\frac{g(x)}{x}.
\tag{1}
$$

At the centre both forces are 0, so the centre always balances. In what follows we follow the balance points other than the centre.

Only the shape is changed. The volume, the mass and ω are not. With mean density $\bar\rho$ and gravitational constant G we took $\omega^2=\frac43\pi G\bar\rho/1.3^3$, the value for which the balance point of a uniform ball lies at 1.3 times the radius. We write R for "long radius ÷ short radius".

- A **flattened ball** (semi-axes proportional to $R^{1/3},R^{1/3},R^{-2/3}$) spins about its short axis, and we look at the equatorial plane. One position on the positive side corresponds to one ring.
- A **stretched ball** (semi-axes proportional to $R^{2/3},R^{-1/3},R^{-1/3}$) spins about a short axis, and we look along the long axis. One position corresponds to two points, one on either side.

## 2 A uniform ellipsoid: everything balances at once

Inside a uniform ellipsoid, gravity along an axis is proportional to the distance from the centre (a classical result [2], [11]). So is the centrifugal force. Hence h has the same value everywhere inside, and the curve is flat, as in the upper middle panel of Figure 2.

For a ball this flat line lies above ω². Flattening lowers it, and at one particular shape it coincides with ω². For that shape all points inside on the equatorial plane balance at once. If the ball is flattened a little more, the line falls below ω², and no balance point is left except the centre.

So when the balance point coming from outside arrives at the surface, everything from the surface to the centre balances at that instant, and next only the centre is left. One cannot say in which order the positions in between were passed. If one regards this as the path for a centre-heavy body, shortened without limit, one may also say that the point jumps from the surface to the centre. This happened at R ≈ 3.875 for the flattened ball and at R ≈ 2.259 for the stretched ball.

This is not a new discovery. Liu, Jiang and Li [3] showed that, as the shape of a uniform ellipsoid is changed, the whole diameter on an axis balances when gravity and spin satisfy exactly the right condition (Section 3.1). They keep the length of the long axis fixed; here the volume is fixed. For a flattened ball the same condition holds for every diameter, so the whole disc of the equatorial plane balances.

## 3 Changing the distribution of mass

Consider a body made of thin ellipsoidal layers of similar shape, whose density changes gradually from the centre to the surface. Let m be the size of a layer (0 at the centre, 1 at the surface) and let the density be $\rho=\bar\rho\,\{1+d\,(m^2-\frac35)\}$. The mean is always $\bar\rho$. The numbers below take the mean as 1.

- **Centre-heavy** (d = −0.5: centre 1.3, surface 0.8). Inside, h decreases outwards. There is one balance point on the positive side; it passes through the surface and goes gradually to the centre.
- **Surface-heavy** (d = 0.5: centre 0.7, surface 1.2). Inside, h increases outwards and has a peak at the surface. When flattening lowers the curve, the centre falls below ω² first, and a new balance point is born at the centre and moves outwards. The original balance point comes from outside. The two meet at the surface and vanish together.

| | flattened: R at the surface | R on arrival or birth at the centre | stretched: R at the surface | R on arrival or birth at the centre |
|:--------------|:-----------|:------------------|:-----------|:------------------|
| centre-heavy | 3.659 | 5.436 (arrival) | 2.155 | 2.830 (arrival) |
| uniform | 3.875 | 3.875 (all at once) | 2.259 | 2.259 (all at once) |
| surface-heavy | 4.107 | 2.307 (birth) | 2.373 | 1.615 (birth) |

Between these two densities the uniform body is the borderline. We also tried other conditions. For centre-heavy bodies: a central density 2, 5 and 21 times that at the surface, and three rates of spin, for which the balance point of a uniform ball lies at 1.1, 1.3 and 2.0 radii. For surface-heavy bodies: d = 0.25, 0.5 and 0.75, and three rates of spin, with 1.1, 1.3 and 1.6 radii. In both cases, for flattened and for stretched balls, the behaviour was the same. But if the spin is fast or the centre very light, the inner balance point was already there in the ball.

These are not the only possibilities. For a body whose density is highest in between (proportional to $0.6+2.6m^2-2.4m^4$), flattening produced a second point at the centre at R = 1.407, the outer point passed through the surface and went inside at R = 3.744, and at R ≈ 4.29 the two met inside the body and vanished.

## 4 Changing the shape

Next we keep the density uniform and move the shape away from an ellipsoid. We take bodies of revolution about the long axis. Let y be the position along the axis (±1 at the ends) and let the square of the radius be proportional to $(1-y^2)(1+ny^2)$; the body is stretched at constant volume. For n = 0 it is an ellipsoid; the smaller n is, the thinner the ends, and the larger n is, the fuller the ends. It spins about an axis perpendicular to the long axis.

![](note01_en_fig2_shapes.png){width=100%}

**Figure 3.** The density is uniform in all three. From left to right, n = −0.6, 0, 2. Above: the shape at the moment when a balance point is at the tip (the broken line is the spin axis). Below: the position of the balance points as the body is stretched.

The bodies with thin ends behaved like the centre-heavy ones. Those with full ends behaved like the surface-heavy ones: a point born at the centre and the point from outside met at the tip and vanished. In the six shapes other than the ellipsoid that we tried, the points never balanced all at once. Only one rate of spin was used here.

| n | −0.6 | −0.3 | 0 | 0.5 | 1 | 2 | 4 |
|:------------------|:-----|:-----|:-----|:-----|:-----|:-----|:-----|
| length ÷ width when a point is at the tip | 1.991 | 2.136 | 2.259 | 2.439 | 2.598 | 2.712 | 2.676 |
| the same on arrival or birth at the centre | 2.581 | 2.407 | 2.259 | 2.068 | 1.934 | 1.680 | 1.346 |

The width is measured where the body is thickest.

The elongated asteroid Kleopatra has thick ends and is shaped like a bone. Jiang, Baoyin and Li [4] and Jiang and Baoyin [5] showed by computation that, when its spin is made faster, a point that was initially outside and one that was inside meet and vanish, first at one end and then at the opposite end. According to [5] this happens on the surface of the asteroid. What is varied there is the spin and not, as here, the shape; but that two points meet at the surface and vanish is the same as on the right of Figure 3. According to [5] there are also cases, such as Ida and Geographos, where they meet inside the body.

## 5 The speed at the surface

We measure the speed with which the position s moves with the shape by the size of its change with respect to the logarithm of R. Differentiating (1) with respect to the shape gives, where $\partial h/\partial s\ne0$,

$$
\text{speed}=\left|\frac{\partial h/\partial\log R}{\partial h/\partial s}\right|.
\tag{2}
$$

At the surface we look at the inside and the outside separately. The numerator says how fast the curve goes down when the shape changes; the denominator is the slope of the curve at that place.

**A smooth surface.** If the surface is smooth and the density varies smoothly up to the surface, the slope is finite both just inside and just outside the surface. But the two are different. By Poisson's equation, with ρ the density just inside the surface,

$$
\Bigl(\frac{\partial h}{\partial s}\Bigr)_{\text{in}}-\Bigl(\frac{\partial h}{\partial s}\Bigr)_{\text{out}}=4\pi G\rho.
\tag{3}
$$

This is why the curves in Figure 2 are bent at the surface. For all the ellipsoids that we computed, the numerator of (2) was not 0 and the slopes were finite. So the speed was not 0 at the surface. For a centre-heavy body the balance point becomes faster as soon as it has crossed the surface. For a surface-heavy body both points arrive at the surface with a finite speed and meet there, because the peak of the curve is a corner at the surface.

For a uniform ellipsoid the slope inside is 0, so the slope outside is −4πGρ. If gravity inside is written g = 2πGρA x (A is a number determined by the shape alone), the speed outside on arrival at the surface is exactly

$$
\text{speed}=\frac12\left|\frac{dA}{d\log R}\right|.
\tag{4}
$$

The computation gave 0.113 for the flattened ball and 0.171 for the stretched ball, in agreement with the formula.

![](note01_en_fig3_speed.png){width=78%}

**Figure 4.** The speed of the balance points of a flattened ball. The three curves for gravity belong to the same bodies as in Figure 2. For the uniform body there is no curve inside, because the position inside is not determined uniquely. The dotted curve is the pair of the angle energy in the earlier paper [1]; it is 0 at the surface (the value at the surface is that of Theorem 4 of [1]).

**A pointed tip.** For n = −1 in the family of Section 4, both ends are pointed like cones. For this body the slope becomes steeper without limit as the tip is approached. Each time the distance |1 − s| to the tip became ten times smaller, the size of the slope increased by 1.737 (in units of $\pi G\bar\rho$). This equals the value calculated by hand when the tip is regarded as a cone. The speed therefore approaches 0.

| distance to the tip | $10^{-2}$ | $10^{-4}$ | $10^{-6}$ | $10^{-8}$ |
|:-----------------|:------|:------|:------|:------|
| speed (inside) | 0.343 | 0.143 | 0.089 | 0.065 |
| speed (outside) | 0.234 | 0.118 | 0.079 | 0.059 |

![](note01_en_fig4_tip.png){width=100%}

**Figure 5.** Left: the shapes at the moment when a balance point is at the tip. Right: the speed when the tip is approached from outside. For the ellipsoid, with its round tip, the speed settles at a constant value. For the body with a pointed tip, it becomes slower the closer the point comes. The dotted curve is the speed with which the pair of the angle energy in the earlier paper [1] approaches a smooth surface.

The pair in the earlier paper stops because the slope of the pushing force (the entropy part) becomes steeper without limit, logarithmically, even at a smooth surface. The slope of gravity is merely bent at a smooth surface, but at a pointed tip it becomes steeper without limit in the same logarithmic way. **What decides whether the point stops is how steep the slope becomes at the surface.**

## 6 Limits

- The computations concern chosen families of shapes, chosen ways of varying the density and a few rates of spin. They do not show anything for all shapes or densities.
- We looked only along an axis. We studied neither balance points off the axes nor the stability of the balance.
- "Moves" and "speed" compare the balance points of different shapes. They are not the speed of matter moving there.
- The shapes were prescribed by us. For the uniform bodies the spin is $\omega^2/(\pi G\bar\rho)=0.607$, faster than 0.449, the greatest value possible for a uniform fluid spheroid [2]. So the shapes here are not shapes of a fluid in equilibrium. On a real body, when a balance point reaches the surface, gravity alone can no longer hold the sand and stones there (for Kleopatra this is discussed in [10]). The story of what happens inside holds for computations that assume that the shape is maintained.
- Earlier work was searched only briefly. There are studies that vary the shape [3] and the spin or the density [4]–[8], and one on the balance on the surface of a rotating ellipsoid [9]. We did not find, within the range searched, the division of Section 3, a formula for the speed of the form (4), or the fact that the speed approaches 0 at a pointed tip; but we do not claim that they do not exist.

## 7 Questions left to specialists

What the computations showed but we have not proved, we leave in the form of questions.

1. **Density.** For a body made of similar ellipsoidal layers: if the density decreases all the way from the centre to the surface, is the behaviour always "through the surface to the centre"? If it increases all the way, is it always "two points meet at the surface and vanish"? How many possibilities are there if the density is highest in between?
2. **Shape.** Among uniform bodies, is it only for ellipsoids that all points inside on an axis balance at once?
3. **Fullness of the ends.** For uniform bodies, what property of the shape decides which behaviour occurs? In Figure 3 it was the fullness of the ends, but we do not know what should be measured for a general shape.
4. **Sharpness.** How does the speed change at an edge, or at tips blunter or sharper than a cone?
5. **Off the axes.** How does the division of the behaviours change for bodies whose three axes all have different lengths?

## 8 Method and checks

The gravity of bodies made of similar ellipsoidal layers was computed by the classical single integral [2]. For the bodies of Figure 3, gravity on the long axis was computed by a single integral along the profile. The balance points were found as roots of (1). Double-precision floating point was used; the pointed tip was computed with 20 digits.

- Gravity inside and outside a ball agreed with the known formulas.
- For a flattened shape (R = 1.8) the value of h in the equatorial plane at 1.6 from the centre (in units of the radius of the uniform ball) was compared with a direct sum over 6 million points. For the uniform body: 0.37588 ± 0.00016 (integral: 0.37596). For a centre-heavy body (central density 5 times that at the surface): 0.36572 ± 0.00013 (integral: 0.36574). The ± is the standard error.
- The two integrals agreed to 12 digits or more for a stretched ellipsoid with R = 2 at s = 0.5 and 1.2.
- Formula (3) agreed with finite differences within 0.03% for five densities.
- The design role and the checking role each computed by their own methods before seeing the draft. All numbers in the table of Section 3 and in the table of Section 4 agreed.

## Process and AI disclosure

"Let us try it with gravity", "no proof is needed", "dig deeper and make it a research note" and "leave the proofs to specialists" were decisions of the author. The author is responsible for the content.

- **Audit** (Claude, Claude Opus 5.6, Anthropic): the initial wording of the question, computations, figures, search of the literature, drafting of this manuscript.
- **Design** (ChatGPT Codex, OpenAI) and **checking** (Claude Code, Claude Opus 5.6, Anthropic): independent computations, and reviews of draft v0.1.

Before computing, the audit role had recorded the expectation that "it does not stop". This was right for smooth bodies and wrong for a pointed tip. The exception of the pointed tip and the example of a body densest in between were found by the checking role and recomputed by the audit role. The design role pointed out that "it does not stop" does not follow merely from the finiteness of the jump in (3), and that the result for uniform ellipsoids is already in [3]. Both were corrected. The revised text was not shown to them. The audit role and the checking role are AIs of the same kind, so they may make the same kind of mistake. All these are internal checks, not external refereeing. AI systems are not authors. This English version was translated from the approved Japanese text by the audit role.

The bibliographic data of [3]–[11] were checked against a registry. The relevant passages were read in the texts themselves by the design role for [3], [6] and [11], by the design role and the checking role for [4] and [5] (both in the arXiv versions), and by the checking role for [10]. The texts of [2], [7], [8] and [9] were not seen.

## Data and code

Repository: <https://github.com/cotaxxxx/bg-triaxial-family> (branch `evidence/triaxial-chat`, `evidence/chat/2026-12-30/RESEARCH_NOTE_01_GRAVITY`)

| Item | commit |
|:-------------------------------|:---------------------------------------------|
| independent computation of the design role | `38cdfd0288896e4370ee1a03324e087f67f3596b` |
| review by the design role | `cec178087ff778ecbaf520d2e4cb32dd7d1bbd6d` |
| independent computation of the checking role | `66bb8adc9d3e82fadba712d79e580c685824b199` |
| review by the checking role | `38d3c8ae5e1d7229c950aad41783beebc1b70e0a` |

\begin{flushright}
Experimental Engineer\\
DAYBREAK project\\
Katsushi Furuta
\end{flushright}

## References

[1] K. Furuta, *Squeeze It, and They Come In from Outside: A Pair of Stationary Points of an Ellipsoid Comes from Infinity, Passes through the Surface, and Vanishes at the Centre*, Version 1.0, Zenodo, 2026. doi:\allowbreak{}10.5281/zenodo.25772763

[2] S. Chandrasekhar, *Ellipsoidal Figures of Equilibrium*, Yale University Press, 1969.

[3] Y. Liu, Y. Jiang, H. Li, Bifurcations of relative equilibrium points during homotopy deformation of asteroids, *Celest. Mech. Dyn. Astron.* 133 (2021), 42. doi:\allowbreak{}10.1007/s10569-021-10040-w

[4] Y. Jiang, H. Baoyin, H. Li, Collision and annihilation of relative equilibrium points around asteroids with a changing parameter, *Mon. Not. R. Astron. Soc.* 452 (2015), 3924–3931. doi:\allowbreak{}10.1093/mnras/stv1554

[5] Y. Jiang, H. Baoyin, Annihilation of relative equilibria in the gravitational field of irregular-shaped minor celestial bodies, *Planet. Space Sci.* 161 (2018), 107–136. doi:\allowbreak{}10.1016/j.pss.2018.06.017

[6] X. Wang, J. Li, S. Gong, Bifurcation of equilibrium points in the potential field of asteroid 101955 Bennu, *Mon. Not. R. Astron. Soc.* 455 (2016), 3724–3734. doi:\allowbreak{}10.1093/mnras/stv2426

[7] T. Wen, X. Zeng, Equilibrium points of heterogeneous small body in finite element method, *Mon. Not. R. Astron. Soc.* 519 (2023), 6077–6087. doi:\allowbreak{}10.1093/mnras/stad119

[8] X. Fu, S. Soldini, Equilibrium point evolution and the associated characteristic curves of an asteroid, *Mon. Not. R. Astron. Soc.* 538 (2025), 2245–2254. doi:\allowbreak{}10.1093/mnras/staf419

[9] V. Guibout, D. J. Scheeres, Stability of surface motion on a rotating ellipsoid, *Celest. Mech. Dyn. Astron.* 87 (2003), 263–290. doi:\allowbreak{}10.1023/B:CELE.\allowbreak{}0000005720.09027.ee

[10] M. Hirabayashi, D. J. Scheeres, Analysis of asteroid (216) Kleopatra using dynamical and structural constraints, *Astrophys. J.* 780 (2014), 160. doi:\allowbreak{}10.1088/0004-637X/780/2/160

[11] G. Di Fratta, The Newtonian potential and the demagnetizing factors of the general ellipsoid, *Proc. R. Soc. A* 472 (2016), 20160197. doi:\allowbreak{}10.1098/rspa.\allowbreak{}2016.0197

\newpage

## Title and summary in Japanese

\begingroup\jafont\XeTeXlinebreaklocale "ja"\XeTeXlinebreakskip=0pt plus 1pt

**重力では、なめらかな境界で止まらない**

**研究ノート 01：形を変えたとき、重力と自転のつり合う所は、表面をどう通るか**

小惑星のように回る物体のまわりには、重力と遠心力がちょうどつり合う所がある。体積も、重さも、自転の速さも変えずに、物体を潰したり伸ばしたりすると、つり合う所は外から表面に近づき、やがて表面に届く。そのとき何が起きるか。

1. **表面がなめらかなら、止まらない。** 先の論文 [1] では、角度から作った量のつり合う所が、表面を通る瞬間に止まった。本物の重力では、調べたなめらかな物体のどれでも、止まらなかった。
2. **先がとがっていれば、重力でも止まる。** 先端が円すいの形をした物体では、つり合う所は先端に近づくほど遅くなり、速さは 0 に近づいた。
3. **重さの分布で、ふるまいが分かれる。** 中へ行くほど重い物体では、つり合う所は表面を通って、少しずつ中心へ行く。外へ行くほど重い物体では、中心で生まれた別のつり合う所が内側から上がってきて、二つは表面で出会って消える。中身が一様な楕円体は、その境目で、ある形になったとたん、中が端から端まで、いっせいにつり合う。次の瞬間には、中心しか残らない。

\endgroup
