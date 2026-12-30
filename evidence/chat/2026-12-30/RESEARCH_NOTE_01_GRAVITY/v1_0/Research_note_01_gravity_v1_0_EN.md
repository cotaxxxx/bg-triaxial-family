---
title: "With Gravity, Balance Points Do Not Stop at a Smooth Boundary"
subtitle: "Research Note 01: How the Balance Points of Gravity and Spin Pass through the Surface when the Shape Changes"
author: "Katsushi Furuta (DAYBREAK) · ORCID 0009-0005-3129-8043"
date: "Version 1.0 · 30 December 2026 · doi:10.5281/zenodo.25774384"
---

**This document is a research note based on computation. Proofs are left to specialists. It has not been peer reviewed.**

## What was found

Around a rotating body such as an asteroid there are places where gravity and the centrifugal force balance exactly. Flatten or stretch the body without changing its volume, its mass or its rate of spin: a balance point approaches the surface from outside and at some moment reaches it. What happens then?

1. **If the surface is smooth, they do not stop.** In the earlier paper [1], the balance points of a quantity made from angles stopped at the moment when they passed through the surface. With real gravity, for every smooth body that we examined, the speed of a balance point approaching the surface did not become 0.
2. **If the tip is a cone, they stop even with gravity.** For a body whose tips are cones, the balance point became slower the closer it came to the tip, and its speed approached 0. At tips sharper than a cone it did not stop.
3. **The distribution of mass decides what happens next.** If the body is denser towards the centre, the balance point passes through the surface and goes gradually to the centre. If it is denser towards the outside, another balance point, born at the centre, comes up from inside, and the two meet at the surface and vanish. A uniform ellipsoid is the borderline between the two: at one particular shape everything inside on the axis we look at, from end to end, balances at once (for a flattened ball, the whole equatorial disc), and immediately afterwards only the centre is left there.

![](note01_en_fig0_sections.png){width=100%}

**Figure 1.** Flattening a rotating body (the broken line is the spin axis, the cross is the centre). The coloured dots are the balance points. If the body is centre-heavy, they pass through the surface and go inside. If it is uniform, there is one shape for which everything inside on the equatorial plane balances (thick line); flattened further, only the centre is left. If it is surface-heavy, a point coming up from inside meets the outer point at the surface and both vanish. The degrees of flattening were chosen so that the stages can be seen.

![](note01_en_fig1_types.png){width=100%}

**Figure 2.** The equatorial plane of a flattened ball. From left to right: centre-heavy, uniform, surface-heavy. Above: how "gravity ÷ centrifugal force" depends on the position. The numbers are "long radius ÷ short radius"; the flatter the body, the lower the curve. The balance points (black dots) are where a curve crosses the broken line at height 1. Below: the position of the balance points as the ball is flattened. The thick line in the middle panel means that all of it balances at once (R ≈ 3.875, rounded to 3.9 in the figure). The vertical dotted line below it means the same.

## 1 Question and setting

The earlier paper [1] studied a quantity of angles, obtained by looking around at an ellipsoid from a point. The quantity splits into a force that pulls and a force that pushes. When a ball is flattened, the places where the two balance come from outside, stop for an instant at the surface, and go inside.

Anyone who reads that paper will probably ask the next question: what happens with real gravity? This note answers the question by computation. The pulling force is the gravity of the body, and the pushing force is the centrifugal force of its spin.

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

For a ball this flat line lies above ω². Flattening lowers it, and at one particular shape it coincides with ω². For that shape all points inside on the equatorial plane balance at once. If the ball is flattened a little more, the line falls below ω², and no balance point is left on the equatorial plane except the centre. The same happens on the long axis of a stretched ball.

So when the balance point coming from outside arrives at the surface, everything from the surface to the centre balances at that instant, and next only the centre is left. One cannot say in which order the positions in between were passed. If one regards this as the path for a centre-heavy body, shortened without limit, one may also say that the point jumps from the surface to the centre. This happened at R ≈ 3.875 for the flattened ball and at R ≈ 2.259 for the stretched ball.

This is not a new discovery. Liu, Jiang and Li [3] showed that, as the shape of a uniform ellipsoid is changed, the whole diameter on an axis balances when gravity and spin satisfy exactly the right condition (Section 3.1). They keep the length of the long axis fixed; here the volume is fixed. For a flattened ball the same condition holds for every diameter in the equatorial plane, so the whole disc of the equatorial plane balances.

## 3 Changing the distribution of mass

Consider a body made of thin ellipsoidal layers of similar shape, whose density changes gradually from the centre to the surface. Let m be the size of a layer (0 at the centre, 1 at the surface) and let the density be $\rho=\bar\rho\,\{1+d\,(m^2-\frac35)\}$. The mean is always $\bar\rho$. The numbers below take the mean as 1.

- **Centre-heavy** (d = −0.5: centre 1.3, surface 0.8). Inside, h decreases outwards. There is one balance point on the positive side; it passes through the surface and goes gradually to the centre.
- **Surface-heavy** (d = 0.5: centre 0.7, surface 1.2). Inside, h increases outwards and has a peak at the surface. When flattening lowers the curve, the centre falls below ω² first, and a new balance point is born at the centre and moves outwards. The original balance point comes from outside. The two meet at the surface and vanish together.

| | flattened: R at the surface | R on arrival or birth at the centre | stretched: R at the surface | R on arrival or birth at the centre |
|:--------------|:-----------|:------------------|:-----------|:------------------|
| centre-heavy | 3.659 | 5.436 (arrival) | 2.155 | 2.830 (arrival) |
| uniform | 3.875 | 3.875 (all at once) | 2.259 | 2.259 (all at once) |
| surface-heavy | 4.107 | 2.307 (birth) | 2.373 | 1.615 (birth) |

The integral for h shows that this division is not limited to these two densities (this was pointed out by the checking role). For bodies made of similar layers, with κ = 1/2 for the flattened ball and κ = 1 for the stretched ball,

$$
h(s)=4\pi G\int_0^1\frac{\rho(s^2t^2)\,t^2}{\bigl(R^2(1-t^2)+t^2\bigr)^{\kappa}}\,dt\qquad(s\le1)
\tag{2}
$$

$$
h(s)=4\pi G\int_0^1\frac{\rho(t^2)\,t^2}{s^{3-2\kappa}\bigl(R^2(s^2-t^2)+t^2\bigr)^{\kappa}}\,dt\qquad(s\ge1).
\tag{3}
$$

The argument of ρ is the square of the size of the layer. If the density keeps decreasing outwards, h decreases outwards inside the body; if the density keeps increasing, h increases there. Outside the body, h always decreases outwards. And at every s, h decreases when R grows. So, if the density at the centre is finite and the ball has exactly one balance point, outside it (and none inside yet), the behaviour is "through the surface to the centre" whenever the density keeps decreasing outwards, and "two points meet at the surface and vanish" whenever it keeps increasing. The uniform body is the borderline.

We also checked individual conditions. For centre-heavy bodies: a central density 2, 5 and 21 times that at the surface, and three rates of spin, for which the balance point of a uniform ball lies at 1.1, 1.3 and 2.0 radii. For surface-heavy bodies: d = 0.25, 0.5 and 0.75, and three rates of spin, with 1.1, 1.3 and 1.6 radii. In both cases, for flattened and for stretched balls, the behaviour was the same. But if the spin is fast or the centre very light, the inner balance point was already there in the ball.

These are not the only possibilities. For a body whose density is highest in between (proportional to $0.6+2.6m^2-2.4m^4$), flattening produced a second point at the centre at R ≈ 1.407, the outer point passed through the surface and went inside at R ≈ 3.744, and at R ≈ 4.29 the two met inside the body and vanished.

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

The elongated asteroid Kleopatra has thick ends and is shaped like a bone. Jiang, Baoyin and Li [4] and Jiang and Baoyin [5] showed by computation that, when its spin is made faster, a point that was initially outside and one that was inside meet and vanish at one end, and then another such pair does so at the opposite end. According to [5] both meetings happen on the surface of the asteroid. What is varied there is the spin and not, as here, the shape; but that two points meet at the surface and vanish is the same as on the right of Figure 3. According to [5] there are also cases, such as Ida and Geographos, where the first pair meets inside the body.

## 5 The speed at the surface

We measure the speed with which the position s moves with the shape by the size of its change with respect to the logarithm of R. Differentiating (1) with respect to the shape gives, where $\partial h/\partial s\ne0$,

$$
\text{speed}=\left|\frac{\partial h/\partial\log R}{\partial h/\partial s}\right|.
\tag{4}
$$

At the surface we look at the inside and the outside separately. The numerator says how fast the curve goes down when the shape changes; the denominator is the slope of the curve at that place for a fixed shape. For the bodies of revolution of Section 4, R is "length ÷ greatest width"; when a body is stretched at constant volume, it grows in proportion to the 3/2 power of the length.

**A smooth surface.** If the surface is smooth and perpendicular to the axis where the axis meets it, and the density varies smoothly up to the surface, the slope is finite both just inside and just outside the surface. But the two are different if there is matter just inside the surface. By Poisson's equation, with ρ the density just inside the surface,

$$
\Bigl(\frac{\partial h}{\partial s}\Bigr)_{\text{in}}-\Bigl(\frac{\partial h}{\partial s}\Bigr)_{\text{out}}=4\pi G\rho.
\tag{5}
$$

This is why the curves in Figure 2 have a corner at the surface. If the slope is finite, the speed is not 0 unless the numerator of (4) is 0. For the bodies described by the integrals (2) and (3) of Section 3, h always decreases when R grows, so the numerator is not 0. Hence, for flattened and stretched balls whose density varies smoothly, a balance point does not stop at the surface. For the six shapes of Section 4 other than the ellipsoid, too, the speed at the tip, computed by both the design role and the checking role, was not 0 on either side. For a centre-heavy body the balance point becomes faster as soon as it has crossed the surface. For a surface-heavy body both points arrive at the surface with a finite speed and meet there, because the peak of the curve is a corner at the surface.

For a uniform ellipsoid the slope inside is 0, so the slope outside is −4πGρ. If gravity inside is written g = 2πGρA x (A is a number determined by the shape alone), the speed outside on arrival at the surface is exactly

$$
\text{speed}=\frac12\left|\frac{dA}{d\log R}\right|.
\tag{6}
$$

The computation gave 0.113 for the flattened ball and 0.171 for the stretched ball, in agreement with the formula.

![](note01_en_fig3_speed.png){width=78%}

**Figure 4.** The speed of the balance points of a flattened ball. The three curves for gravity belong to the same bodies as in Figure 2. For the uniform body there is no curve inside, because the position inside is not determined uniquely. The dotted curve is the pair of the angle energy in the earlier paper [1]; it is 0 at the surface (the value at the surface is that of Theorem 4 of [1]).

**A conical tip.** For n = −1 in the family of Section 4, both ends are pointed like cones. For this body the slope becomes steeper without limit as the tip is approached. The increase in the size of the slope for each tenfold reduction of the distance |1 − s| to the tip approached 1.737 as the tip was approached (in units of $\pi G\bar\rho$). This equals the value calculated by hand when the tip is regarded as a cone. The size of the numerator of (4) approached about 0.82, not 0. The speed therefore approaches 0.

| distance to the tip | $10^{-2}$ | $10^{-4}$ | $10^{-6}$ | $10^{-8}$ |
|:-----------------|:------|:------|:------|:------|
| speed (inside) | 0.343 | 0.143 | 0.089 | 0.065 |
| speed (outside) | 0.234 | 0.118 | 0.079 | 0.059 |

![](note01_en_fig4_tip.png){width=100%}

**Figure 5.** Left: the shapes at the moment when a balance point is at the tip. Right: the speed when the tip is approached from outside. For the ellipsoid, with its round tip, and for a tip sharper than a cone (radius proportional to $(1-y^2)^{3/2}$), the speed settles at a constant value. For the body with a conical tip, it becomes slower the closer the point comes. The dotted curve is the speed with which the pair of the angle energy in the earlier paper [1] approaches a smooth surface along the short axis of a flattened ball (approximate values for distances of $10^{-4}$ and less).

**Tips sharper than a cone.** A pointed tip does not always stop the balance point. We compared bodies whose radius is proportional to $(1-y^2)^p$. Here p = 1/2 is the ellipsoid and p = 1 the cone; the larger p is, the sharper the tip.

| tip | slope at the tip (inside / outside; units $\pi G\bar\rho$) | speed at the tip (inside / outside) |
|:---------------------|:------------------|:------------------|
| round (p = 1/2) | 0 / −4.00 | — / 0.171 |
| cone (p = 1) | steeper without limit | towards 0 / towards 0 |
| sharper than a cone (p = 3/2) | −2.90 / −2.90 | 0.290 / 0.290 |
| sharper still (p = 2) | −2.14 / −2.14 | 0.383 / 0.383 |

At the tips sharper than a cone the slopes inside and outside are the same, without the jump in (5), because there is hardly any matter close to the tip. For p = 3/4, a little blunter than a cone, the speeds computed down to a distance of $10^{-7}$ were 0.293 inside and 0.115 outside, and did not tend to 0. Among the five tips that we examined, only the cone stopped the balance point.

The pair in the earlier paper stops because the slope of the pushing force (the entropy part) becomes steeper without limit, logarithmically, even at a smooth surface. With gravity, the curve has a corner at a smooth surface, and its slope jumps by a finite amount. At a conical tip the slope becomes steeper without limit in the same logarithmic way. **As long as the numerator of (4) is not 0, what decides whether the point stops is how steep the slope becomes at the surface.**

## 6 Limits

- The computations concern chosen families of shapes, chosen ways of varying the density and a few rates of spin. They do not show anything for all shapes or densities.
- We looked only along an axis. We studied neither balance points off the axes nor the stability of the balance.
- "Moves" and "speed" compare the balance points of different shapes. They are not the speed of matter moving there.
- The shapes were prescribed by us. In the basic setting the spin is $\omega^2/(\pi G\bar\rho)\approx0.607$, faster than about 0.449, the greatest value possible for a uniform fluid spheroid (Maclaurin spheroid) [2]. So the shapes here are not shapes of a fluid in equilibrium. On a real body, when a balance point reaches the surface, gravity alone can no longer hold the sand and stones there (for Kleopatra this is discussed in [10]). The story of what happens inside holds for computations that assume that the shape is maintained.
- Earlier work was searched only briefly. There are studies that vary the shape [3] and the spin or the density [4]–[8], and one on the stability of motion along the surface of a rotating ellipsoid [9]. We did not find, within the range searched, the division of Section 3, a formula for the speed of the form (6), or the fact that the speed approaches 0 at a conical tip; but we do not claim that they do not exist.

## 7 Questions left to specialists

What the computations showed but we have not proved, we leave in the form of questions.

1. **Density.** Does the division of Section 3 also hold when the three axes all have different lengths, or when the shape is changed in other ways? How many possibilities are there if the density is highest in between?
2. **Shape.** Among uniform bodies of revolution about the long axis, is it only for ellipsoids that all points inside on that axis balance at once?
3. **Fullness of the ends.** For uniform bodies, what property of the shape decides which behaviour occurs? In Figure 3 it was the fullness of the ends, but we do not know what should be measured for a general shape.
4. **Sharpness.** Among tips, does the speed approach 0 only for a cone? What happens at an edge?
5. **Off the axes.** How do the balance points off the axis that we look at move with the shape?

## 8 Method and checks

The gravity of bodies made of similar ellipsoidal layers was computed by the classical single integral [2]. For the bodies of Figure 3, gravity on the long axis was computed by a single integral along the profile. The balance points were found as roots of (1). Double-precision floating point was used; the pointed tips were computed with a working precision of 20 digits or more.

- Gravity inside and outside a ball agreed with the known formulas.
- For a flattened shape (R = 1.8) the value of h in the equatorial plane at 1.6 from the centre (in units of the radius of the uniform ball) was compared with a direct sum over 6 million points. For the uniform body: 0.37588 ± 0.00016 (integral: 0.37596). For a centre-heavy body (central density 5 times that at the surface): 0.36572 ± 0.00013 (integral: 0.36574). The ± is the standard error.
- The two integrals agreed to 12 digits or more for a stretched ellipsoid with R = 2 at s = 0.5 and 1.2.
- Formula (5) agreed with finite differences within 0.03% for five densities.
- The design role and the checking role each computed by their own methods before seeing the draft. All numbers in the table of Section 3 and in the table of Section 4 agreed.
- The integrals (2) and (3) of Section 3 agreed to 15 digits with a separately written computation of gravity. The numbers for the tips sharper than a cone were computed separately by the checking role and the audit role, and agreed.

## Process and AI disclosure

"Let us try it with gravity", "no proof is needed", "dig deeper and make it a research note" and "leave the proofs to specialists" were decisions of the author. The author is responsible for the content.

- **Audit** (Claude, Claude Opus 5.6, Anthropic): the initial wording of the question, computations, figures, search of the literature, drafting of this manuscript.
- **Design** (ChatGPT Codex, OpenAI) and **checking** (Claude Code, Claude Opus 5.6, Anthropic): independent computations, and reviews of drafts v0.1 and v0.5.
- **Outside reader** (Gemini, Google): read draft v0.6 in Japanese and English throughout. It reported checking formulas (2)–(6) and recommended additions such as the unit of the slopes and the conditions for (5). It did not report recomputing the numbers in the tables.

Before computing, the audit role had recorded the expectation that "it does not stop". This was right for smooth bodies and wrong for a conical tip. The exception of the conical tip and the example of a body densest in between were found by the checking role and recomputed by the audit role. The design role pointed out that "it does not stop" does not follow merely from the finiteness of the jump in (5), and that the result for uniform ellipsoids is already in [3]. Both were corrected. The next draft, v0.5, said that the point stops "if the tip is pointed". Both roles read the Japanese and English texts of v0.5. The checking role pointed out that the point does not stop at tips sharper than a cone, and what follows from the integrals (2) and (3); the design role pointed out that the speed also depends on the numerator of (4), and that 1.737 is a value reached close to the tip. These points were corrected as well. The text after that was not shown to them. Version 0.6 was read by the outside reader, and wording was added in response. The audit role and the checking role are AIs of the same kind, so they may make the same kind of mistake. All these are internal checks, not external refereeing. AI systems are not authors. This English version was translated from the approved Japanese text by the audit role.

The bibliographic data of [3]–[11] were checked against a registry. The relevant passages were read in the texts themselves by the design role for [3], [6] and [11], by the design role and the checking role for [4] and [5] (both in the arXiv versions), and by the checking role for [10] (in the arXiv version). The texts of [2], [7], [8] and [9] were not seen.

## Data and code

Repository: <https://github.com/cotaxxxx/bg-triaxial-family> (branch `evidence/triaxial-chat`, `evidence/chat/2026-12-30/RESEARCH_NOTE_01_GRAVITY`)

| Item | commit |
|:-------------------------------|:---------------------------------------------|
| independent computation of the design role | `38cdfd0288896e4370ee1a03324e087f67f3596b` |
| review by the design role | `cec178087ff778ecbaf520d2e4cb32dd7d1bbd6d` |
| independent computation of the checking role | `66bb8adc9d3e82fadba712d79e580c685824b199` |
| review by the checking role | `38d3c8ae5e1d7229c950aad41783beebc1b70e0a` |
| final check by the design role | `1b96902c423795b9a3995b1cd5c25cf4c85c2ce6` |
| final check by the checking role | `3c33629ab13e98f6b6b2f2af344bc03fd0bf7127` |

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

1. **表面がなめらかなら、止まらない。** 先の論文 [1] では、角度から作った量のつり合う所が、表面を通る瞬間に止まった。本物の重力では、調べたなめらかな物体のどれでも、表面に近づくつり合う所の速さは 0 にならなかった。
2. **先端が円すいなら、重力でも止まる。** 先端が円すいの形をした物体では、つり合う所は先端に近づくほど遅くなり、速さは 0 に近づいた。円すいより鋭い先端では、止まらなかった。
3. **重さの分布で、ふるまいが分かれる。** 中へ行くほど重い物体では、つり合う所は表面を通って、少しずつ中心へ行く。外へ行くほど重い物体では、中心で生まれた別のつり合う所が内側から上がってきて、二つは表面で出会って消える。中身が一様な楕円体は、その境目で、ある形になったとたん、見ている軸の上では、中が端から端まで、いっせいにつり合う（潰した球では、赤道面の中の全部）。次の瞬間には、その上には中心しか残らない。

\endgroup
