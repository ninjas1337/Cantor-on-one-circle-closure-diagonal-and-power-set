# Cantor on one circle: closure, diagonal and power set

Sanjin Redzic · 29 December 2026

My interest in this began with episode 488 of the Lex Fridman Podcast, where the guest was the mathematician and philosopher Joel David Hamkins [13]. He explained that some infinities are larger than others. My reaction was: no way! There is only one infinity, and they are all the same. Then I started to understand a little bit, and I was totally blown away.

The purpose of this paper is not to find new mathematics. It is to understand what already exists from different points of view, because we all have different mental foundations for mathematics. I am trying to understand Cantor on my own terms, without leaving out any of the mathematics, and with credit where credit is due.

Why a circle? I have always seen a circle as infinitely many beginnings and ends. Any point can be either one, and because the circle closes, once you choose the beginning you have chosen the end at the same time. So I tried to understand the diagonal proof on circles, where a table had not helped me.

That led me towards one realisation. The most important threshold for understanding the proof is surjectivity: does every picture have a holder? It was so for me, and perhaps it is for others.

One circle carries three cardinalities: its rational points, all its points, and all the ways to colour it with 0 and 1. Three operations move between them: closure, diagonalisation and power set. This paper gives each a separate geometric form on the circle, and shows how to keep their meanings apart. Cantor’s diagonal appears first as people on a circle who look at themselves, then as a spiral across rings of different sizes, and then as a closed helix on a torus. All of the mathematics is known. What the paper offers is one more point of view.

## Cantor and the circle

Starting from a circle felt natural to me. I did not know how close it lies to Cantor’s own work.

Almost twenty years before the diagonal proof, Cantor studied series of sines and cosines. In an 1872 paper on the interval [0, 2π], he used the limit points of a set and gathered them in what he called its derived set [8, 9]. This work is described as a source of his later set theory [10]. A set together with its derived set is its closure, so one of the three operations in this paper goes back to it.

The link to the circle is an interpretation made here. Sines and cosines repeat after 2π, so 0 and 2π can be treated as one point, and the interval becomes one turn of a circle. The 1891 proof itself uses no circle [1].

The diagonal was not his first proof, either. In 1874 he had already shown, in another way, that the real numbers cannot be put on a list [18].

## What “larger” means

The point of this paper is to show how four ideas differ: cardinality, one more, the power set and closure. I needed that as much as any reader. Figure 1 puts them side by side.

![Four panels: two rings paired by lines from the centre, a list with one new thing added, three points and their eight pictures, and rational points beside the whole circle](../figures/fig-01-four-ideas.png)

Figure 1. Panel A draws twelve of the lines that pair the two rings. Panel B makes room for a new thing by moving every other thing one line down. Panel C uses only three points, so that all pictures can be shown. Panel D shows the rational points with denominators up to 9. All of them together come arbitrarily near every point of the circle.

**Cardinality asks: do they fit?** Two sets have the same cardinality if their members can be paired up with none left over. One pairing that works is enough. If the first set fits inside the second, and no pairing works however it is tried, the second has the larger cardinality.

Length and dimension do not matter. A line from the centre meets a small ring and a large ring once each, so the two rings have equally many points. Cantor showed that even a line segment and a space of higher dimension can be paired up point by point [11].

This picture is at least as old as Galileo, who studied two circles around one centre in 1638 [14, 15]. Hamkins mentions this in the podcast too [13]. He tried to explain the difference in length by infinitely many, infinitely small gaps. In the same book he paired every whole number with its square, although most whole numbers are not squares. His conclusion was that “equal”, “greater” and “less” cannot be used about the infinite. That is close to my own first reaction. Cantor kept the pairing and asked something new: is there a case where every way of pairing leaves something out?

| Idea | What it does | Effect on the cardinality of an infinite set |
| --- | --- | --- |
| Cardinality | Compares two sets | None: it only measures |
| One more | Adds one new member | None |
| Power set | Takes all pictures on the set at once | Always larger |
| Closure | Adds everything the set comes arbitrarily near | Depends on the set and on the topology |

**Hilbert’s hotel** shows how much room a list has [16]. The hotel has rooms 1, 2, 3 and so on, and every room is taken. When one more guest arrives, everyone moves one room up, and room 1 is free. When an endless bus arrives, everyone moves to the room with twice their number, and all the odd rooms are free. Even an endless line of endless buses can be given rooms. The section on rays that split forever describes a bus that cannot.

The diagonal makes one new picture, and one more never makes an infinite set larger. If only one way of handing out the pictures missed one, that would show nothing. Cantor’s proof works because every way does.

## People on a circle

Let S be a circle of circumference 2π, and think of every point on it as a person. Each person holds a picture of the whole circle, in which every point is either filled or empty. Write K for the set of all such pictures.

Ask each person one question: in your own picture, are you filled or empty? Then make a new picture in which everyone gets the opposite of their answer. Figure 2 shows this for eight people.

![Eight small circles around a larger one; each small circle is one person's picture, and the larger one is the new picture](../figures/fig-02-people-on-a-circle.png)

Figure 2. Each small circle is the picture held by the person at that place. Orange marks the person’s own place in it. The green circle in the middle takes the opposite each time.

Eight people only show how the rule works. They have 2⁸ = 256 possible pictures, so some must be left over by plain counting. The argument below does not count, so it covers the whole circle too.

This is the argument about people and committees that Hamkins tells in the podcast [13]. There, every committee is named after a person, and the committee of all who are not on their own one is named after nobody. Here the people are the points of a circle, and the committees are pictures of it.

**Proposition 1 (Cantor, 1891).** However the pictures are handed out, nobody holds the new picture. So there are more pictures of the circle than points on it.

**Why it holds.** Let F(θ, φ) be the value at place φ in the picture of person θ, with 0 for empty and 1 for filled. The new picture is g(θ) = 1 − F(θ, θ). At place θ it differs from the picture of person θ. This holds for every θ, so nobody holds g, and no handout reaches all of K. There are at least as many pictures as points, since each point gives the picture in which only that point is filled. ∎

Nobody has to be asked first. Starting at another person gives the same new picture.

**There is no largest infinity.** Nothing in this argument is special to the circle. Replace its points by the members of any set, and let each of them hold a picture of that set. So the pictures are always more than the set, the pictures of the pictures are more again, and it never stops.

## The key word: surjective

Handing out the pictures is a map from points to pictures. Two questions about such a map are easy to mix up.

| Word | The question | Can the answer be yes? |
| --- | --- | --- |
| Injective | Does everyone hold a different picture? | Yes. Give each person the picture in which only their own point is filled. |
| Surjective | Does every picture have a holder? | Never. The new picture has none. |

Figure 3 shows the second question for three people. A circle with three places has eight pictures, and the green one is the opposite of the three orange answers. There are 512 ways of handing out the pictures, and in none of them does anyone hold the green one. An [interactive version](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/interactive/08-the-picture-nobody-holds.html) tries them all.

![Three people with one picture each, and below them all eight pictures with who holds them; the new picture is green and held by nobody](../figures/fig-03-the-picture-nobody-holds.png)

Figure 3. Above, what three people hold, with each person’s own place in orange. Below, all eight pictures and who holds them. The green one is the new picture.

With three people, some pictures are left over by plain counting. The point is that the rule always finds one of them, and that it does so for infinitely many people too, where counting no longer helps.

A map that is both pairs up two sets with none left over, and then they have the same cardinality.

In these words, Proposition 1 says: **no map from the points of the circle to its pictures is surjective.** The word “no” matters as much as the word “surjective”. A single map that misses something shows little. Sending each whole number n to n + 1 leaves out the first number, but sending each n to itself leaves out none. For the circle, every map leaves something out. The diagonal finds it, whether or not the map is injective.

This is a realisation I made while working to truly understand the proof: the most important thing is to understand surjectivity.

## The jump: rays that split forever

The lines in panel A of Figure 1 run straight from a small ring to a large one. Each point gets one partner, so such lines can only show that the rings are equal. I wanted the rays to spread, with something new between them on the large circle.

If the small circle already has all its points, spreading changes nothing. One pairing that works is enough, and no other drawing can undo it. So let the small circle have only a list of places, numbered 1, 2, 3 and so on. Now it matters how the rays spread.

| What each ray does | The rays that reach the large circle |
| --- | --- |
| Runs straight | A list |
| Splits once, into two or a million | Still a list |
| Splits once into an endless list, such as all the fractions in between | Still a list |
| Splits in two again and again, forever | More than any list |

The third line is the trap. Infinitely many new points between every two old ones are not enough, and Hilbert’s hotel has room for them all. The jump comes only in the last line, which Figure 4 shows.

![Rays spreading from a small circle and splitting in two again and again; without gaps they fill the large circle, with gaps they end in the Cantor set](../figures/fig-04-rays-that-split-forever.png)

Figure 4. Rays from four places, drawn up to seven splits. Orange marks one ray, with the same choices in both panels. In panel B, the middle third is left out at every split. Green marks where the rays end.

Follow one ray outwards. At every split it turns left or right, so a ray that never stops is an endless row of choices, 0 or 1. Up to any ring in the figure there are finitely many rays, and all the places where rays split can be put on one list. The endless rays cannot.

**Why no list is enough.** Take any list of endless rays from the same place. Follow a new ray from there, and at split n turn the opposite way from ray n on the list. The new ray differs from ray n at split n, for every n, so it is not on the list. No map from a list to these rays is surjective.

The endless rays are Cantor’s fractal, the Cantor set [12], restated on a circle. If the middle third is left out at every split, the ends of the rays are exactly that set, bent around the circle. Without gaps, the ends fill the whole circle. Both panels have equally many rays, but the ends in panel A have length 2π and those in panel B have length 0.

In panel A, two different rays can end at the same point, just as 0.0111… and 0.1000… are the same number in base two. That happens only at a list of points, so the circle still has more points than any list.

I think this is the most important step for understanding surjectivity. A list always has room for more, and still no list can cover these rays.

## Rings of different sizes

All the pictures fit on one page if each person gets a ring of their own size. Give person θ, with 0 < θ ≤ 2π, the ring of radius θ/2π. Draw a small dot for empty and a large dot for filled.

Person θ finds themselves on their own ring at angle θ. These places lie on the curve r = θ/2π, an Archimedean spiral. The spiral is everyone looking at themselves.

![Eight concentric rings with small and large dots, an orange spiral through one dot on each ring, and green dots outside](../figures/fig-05-rings-of-different-sizes.png)

Figure 5. The same eight pictures as in Figure 2, now as rings of different sizes. The spiral joins the places where people find themselves. The green dots on the outside are the new picture.

The page asks for one choice. Going around the circle, the rings grow, and at some person the sizes must start over. That person marks both the beginning and the end.

The size of a ring says nothing about cardinality. A small ring and a large ring have equally many points, as panel A of Figure 1 shows.

Turning the rings does not bring the missing picture in. If every ring is turned by the same angle, the spiral meets each one at another place, and the same rule again gives a missing picture. What matters is that no two rings are read at the same place. Their values there could be opposite, and then no picture could differ from both at that place.

## Rings of equal size: the torus

The choice disappears if all rings have the same size. Stand them up around the circle, each at its own person. Together they form a torus, and no size starts over anywhere. The ring of person θ, with its dots, is their picture: the function F(θ, ·).

The places where people find themselves now form the closed helix θ = φ. It goes once around each way and meets every ring exactly once. Only the positions have changed, so the argument is the same.

![A square table with its diagonal, beside a torus where the diagonal is a closed helix](../figures/fig-06-torus-closed-helix.png)

Figure 6. The dark line is the ring of one person, and orange marks where people find themselves. The dot is the only place where the two meet. Dashed parts are on the hidden side of the torus.

**Why the pictures cannot all fit.** Read the values along the helix and give every person the opposite one. The result is a picture on a ring. If it stood on the torus, it would stand at some person X. Where the helix crosses that ring, its value would have to be the opposite of itself. So no ring on the torus carries this picture.

Adding it does not help. Every place is taken, and if the pictures are handed out again to make room, the helix gives another missing picture. One missing picture is enough for Cantor’s proof, but the torus misses far more. With the cardinalities defined below, it holds at most **c** of the 2<sup>**c**</sup> pictures. This comes from the cardinalities, not from the shape: no collection of **c** pictures contains them all.

This argument does not need the helix to close. The open spiral does the same work. Closing matters for continuity, as the section on what a circle adds explains.

## When the pictures form a list

The best-known form of the argument is about lists. There, the people are numbered 1, 2, 3, and so on, and each picture is an endless row.

A row is an infinite sequence of circles, each either small or large. Small stands for 0 and large for 1, so a row is an infinite binary sequence.

1. Take any list of rows: row 1, row 2, row 3, and so on.
2. Bend row n into a ring of radius n around a common centre. Place k sits at the same angle on every ring, and the angles increase with k through one turn.
3. Draw the spiral that meets ring n at place n.
4. Build a new row. Its circle n has the opposite size to the circle the spiral meets on ring n.

Figure 7 shows the first six rows and six places. The straight diagonal in panel A and the spiral in panel B pick exactly the same circles.

![Six rows of small and large circles as a table with a diagonal, and as rings with a spiral, above the new row](../figures/fig-07-list-as-table-and-rings.png)

Figure 7. Orange circles are the ones picked, and green circles form the new row. In panel B, row 1 is the innermost ring and the numbers around the edge give the place.

## Why every list misses a row

**Theorem (Cantor, 1891).** No list contains every infinite row of small and large circles.

**Why it holds.** Let s(n, k) be the size of circle k in row n, with value 0 or 1. Define the new row by t(n) = 1 − s(n, n). For every n, the new row and row n have different sizes at place n. So the new row is not row n, for any n, and is not on the list. The list was arbitrary, so every list misses at least one row. ∎

Adding the new row to the list does not help. The longer list is again a list, and its own spiral gives another missing row.

Bending changes positions and leaves every size as it was, so the argument is the same for the table and for the rings.

**Exact radii.** To fit infinitely many rings in a unit disc, give ring n the radius r = 1 − 2⁻ⁿ and place k the angle θ = 2π(1 − 2⁻ᵏ). The picked circles then satisfy r = θ/2π, which is an Archimedean spiral. The rings crowd towards the edge, so the drawn circles must shrink too. A circle of radius a·2<sup>−(n+k)</sup> works, with one small constant a for each of the two sizes. Size is then read relative to position.

## One circle, three cardinalities

Write ℵ₀ for the cardinality of an infinite list and **c** = 2<sup>ℵ₀</sup> for the cardinality of the continuum.

| On the same circle | Cardinality |
| --- | --- |
| Rational points: angle 2πq with q rational | ℵ₀ |
| All points | **c** |
| All pictures: every way to give each point 0 or 1 | 2<sup>**c**</sup> |

A larger infinity does not need more points. It can live in the functions on the points that are already there. The circle has more pictures than points.

**Why c = 2<sup>ℵ₀</sup>.** The endless 0/1 rows have cardinality 2<sup>ℵ₀</sup>, since each of ℵ₀ places gives two choices. In panel A of Figure 4, every such row is a ray: its first two digits choose the starting place, and the rest choose left or right. The ends of the rays fill the circle. Two rays share an end only at a list of points, so take away one ray from each such pair. Taking a list away from a set that is larger than any list does not change its cardinality, by the same trick as in Hilbert’s hotel. The rays that are left pair up with the points of the circle.

**Is there anything in between?** Cantor asked whether some infinity lies between ℵ₀ and **c**. The claim that none does is called the continuum hypothesis. He tried to settle it and could not. Gödel showed in 1938 that the usual axioms of set theory cannot refute it, and Cohen showed in 1963 that they cannot prove it, as long as those axioms are consistent [18]. So those axioms leave the question open.

The first two look alike when drawn, because the rational points leave no visible gap. Length tells them apart: the rational points have total length 0, and the circle has length 2π. Length here means Lebesgue measure. The rule works one way only. Every set that can be listed has length 0, but the Cantor set also has length 0 and cannot be listed [12].

![Four circles: rational points as dots, short arcs covering them, the full circle, and one colouring of the circle](../figures/fig-08-three-cardinalities.png)

Figure 8. Panel A shows the rational points with denominators up to 9. In panel B, each arc is half as long as the one before it on the list. Panel D is a single object in the largest of the three sets.

**Proposition 2.** No list contains every point of the circle.

**Why it holds.** Take any list of points and a number ε between 0 and 2π. Cover point n with an open arc of length ε/2ⁿ. The arcs have total length at most ε. If the list held every point, the arcs would cover the circle. The circle is compact, so finitely many of them would do, and their lengths would add up to at least 2π. That is impossible. ∎

## Three operations

A single point of K is a whole picture. The torus S × S is a table: its point (θ, φ) means row θ, place φ.

| Operation | Takes in | Gives back | Needs |
| --- | --- | --- | --- |
| Power set | The circle S | The whole space K | Only the set S |
| Diagonalisation | A table F: a 0/1 colouring of the torus | One picture, g(θ) = 1 − F(θ, θ) | A table and a flip that fixes no value |
| Closure | A collection of pictures in K | The collection and everything it comes arbitrarily near | A topology on K |

The three have different inputs and outputs, so none of them can stand in for another.

Diagonalisation is the argument from the first sections. It makes one new picture. It does not build the larger set. It shows that the power set is larger. Cantor’s own paper treats this case with functions on an interval [1].

## Closure: what a helix can approach

Closure adds limit points. How much it adds depends on the set and on the topology.

**On the plane.** Let a sequence of points wind towards the circle, turning by a fixed fraction α of a turn at each step: point n has radius n/(n + 1) and angle 2πnα.

**Proposition 3.** If α = p/q in lowest terms, the sequence gathers at exactly q points of the circle. If α is irrational, it gathers at every point of the circle.

![Points winding towards a circle along five rays, and points spreading along the whole circle](../figures/fig-09-rational-and-irrational-step.png)

Figure 9. The first 400 points for a rational and an irrational step. The radius is drawn as n/(n + 12) so that the early points are easier to see.

**Why it holds.** The radii tend to 1, so every limit point lies on the circle. For α = p/q the angles repeat with period q and take q different values. For irrational α no angle repeats. Divide the circle into m equal arcs. Among any m + 1 steps, two land in the same arc, so some number of steps turns by less than 1/m of a turn, but not by 0. Repeating that turn passes within 1/m of a turn of every point, from any starting step. ∎

In the irrational case the ℵ₀ points have a limit set of cardinality **c**, yet the sequence never touches the circle. The helix is caught by the limit, not by the larger cardinality. A sequence can just as well be caught by a single point.

**On the space of pictures.** Give K the topology of pointwise convergence. Two pictures are then near when they agree at finitely many chosen points.

**Proposition 4.** Let A be the pictures that are 1 on finitely many arcs with rational endpoints and 0 elsewhere. Then A is countable and its closure is all of K.

**Why it holds.** There are only countably many finite sets of rational endpoints. Take any picture f and any finite set of points. Put a rational arc around each chosen point where f is 1, short enough to miss the other chosen points. This picture in A agrees with f at all of them. ∎

Here closure goes from ℵ₀ to 2<sup>**c**</sup>, the same set the power set gives. The routes are different. Closure uses nearness, and the power set uses none. Sequences are not enough to show the jump. The points of A form only **c** different sequences. Each sequence has at most one limit, since two different pictures differ at some point. So all their limits together number at most **c**. The closure must therefore be read from nearness at finitely many points, not from limits of sequences.

## Keeping the operations apart

Change one ingredient and see which operation notices.

| Change | Power set | Diagonalisation | Closure |
| --- | --- | --- | --- |
| Give K the discrete topology | Unchanged | Unchanged | Adds nothing |
| Use a table where every row is all 0 | Unchanged | Gives the all-1 picture | The rows are already closed |
| Repeat the operation | Larger every time | One new picture each time | Nothing new after the first time |

The second line shows that diagonalisation is not a limit process. The all-1 picture is not in the closure of the rows.

## The complex helix

Bending a row into a ring can be done by the complex exponential. Write a position in the table as t = u + iv, where u is the place and v is the row. Fix a step angle δ > 0 and define:

**Γ(t) = (e<sup>iδt</sup>, t), where e<sup>iδt</sup> = e<sup>−δv</sup> · e<sup>iδu</sup>**

- Row v lies on a circle of radius e<sup>−δv</sup>, so circles of different sizes appear by themselves.
- The second coordinate keeps the turns apart, so Γ is injective. Different whole-number positions stay at least 1 apart in ℂ², so nothing is crowded there as it is in the disc.
- The diagonal is the straight line t = (1 + i)s. In the first coordinate it is the logarithmic spiral r = e<sup>−θ</sup>, with θ = δs.

![Straight rows with a diagonal line, the same rows as rings with a logarithmic spiral, and three rows as helices around an axis](../figures/fig-10-complex-helix.png)

Figure 10. The map Γ with δ = π/6, which gives twelve places per turn. Orange marks the diagonal. Row 1 is the outermost ring in panel B, unlike in Figure 7. Panel C shows rows 1 to 3.

The same map covers a list, where u and v are positive whole numbers, and a row at every real number, where u and v are any reals. If F(v, u) is the value at place u in row v, the missing row is g(s) = 1 − F(s, s) in both cases.

## Layout and cardinality

Bending cannot raise the cardinality. Whatever escapes from the rings also escapes from the straight rows, and the other way round.

**Proposition 5.** Every injective layout misses exactly the same rows as the straight table.

**Why it holds.** A layout moves position (x, y) to a new point and leaves the value F(x, y) as it was. The rows are therefore the same functions of y as before, and so are the functions they miss. ∎

**Proposition 6.** A table with rows and places both indexed by a set X can be laid out in the plane exactly when |X| ≤ **c**.

**Why it holds.** If |X| ≤ **c**, choose an injective map a from X to (0, 1]. Put position (x, y) at radius a(x) and angle 2πa(y). The diagonal then lies on the spiral r = θ/2π. Conversely, a layout sends the places of any one row to different points, and the plane has only **c** points. ∎

The same limit holds in every ℝⁿ and ℂⁿ, so a helix reaches no further than a flat spiral. The cardinality grows only when whole functions become the new objects:

| Step | Cardinality | Larger than **c**? |
| --- | --- | --- |
| Real numbers to complex numbers | **c** | No |
| Plane to ℝⁿ or ℂⁿ, helix included | **c** | No |
| All 0/1 functions on a continuum of places | 2<sup>**c**</sup> | Yes |
| One free phase on each of **c** rings (a product of circles) | 2<sup>**c**</sup> | Yes |
| Taking all 0/1 functions n times, starting from ℕ | ℶₙ | Yes, from n = 2 |

Each step works equally well for straight rows.

## What a circle adds

A circle allows a continuous flip, and a closed segment does not. Let each position carry a phase, a point on the unit circle S¹, in place of a size.

Turning the circle by an angle α that is not a multiple of 2π is continuous and moves every point. On the segment [0, 1], every continuous map h leaves some point fixed. The reason is that h(x) − x is at least 0 at x = 0 and at most 0 at x = 1, so it is 0 somewhere between.

**Proposition 7.** Let X be a topological space and let F: X × X → S¹ be continuous. Then some continuous function from X to S¹ is not one of the rows F(x, ·).

**Why it holds.** Let g(x) = e<sup>iα</sup>F(x, x), which is continuous. If g were the row F(b, ·), then at b we would have F(b, b) = e<sup>iα</sup>F(b, b), which is impossible. ∎

Take X = (0, 1]. There are **c** rows and **c** continuous functions from X to S¹, so counting alone allows a complete collection. Proposition 7 says that no such collection varies continuously. What escapes here is not a larger infinity. It is continuity.

This is where the closed helix does real work. Take X = S, so that F gives every point of the torus a phase and varies continuously. The helix returns to its starting point, so g does too, and g is continuous on the whole circle. On the flat page the rings on either side of the cut need not match, and g could jump there.

Three cautions apply. The gain comes from having values on a circle, not from laying the rows out as rings. An unbounded line also has a continuous flip, x → x + 1, so the contrast is with closed segments. For values in [0, 1], McCallum reaches a similar conclusion by a different argument [4].

## What is known, and where it comes from

All of the mathematics here is known, and finding new mathematics was never the purpose. The table shows where each part comes from. Some ways of drawing it were not found in a short web search on 28 December 2026, but they may well exist.

| Part | Status |
| --- | --- |
| The diagonal proof | Known: Cantor 1891 [1] |
| One scheme behind many diagonal arguments | Known: Lawvere 1969 [2], Yanofsky 2003 [3] |
| Visual marks instead of digits | Known: [coloured squares](https://krita-artists.org/t/mathematician-georg-cantor/12659), [coloured circles](https://nseverkar.medium.com/the-diagonalization-argument-53dca529570e) |
| Circle size as the digit | Not found in the search |
| Rows as rings, diagonal as a spiral | Not found in the search |
| Circle, torus and closed helix as one model for three operations | Not found in a brief search |
| Rows bent by the complex exponential | Elementary; earlier use with Cantor’s table not searched for |
| Continuous flip by rotation | Known scheme: Lawvere 1969 [2]; related: McCallum 2020 [4] |
| Countability shown by covering with short arcs | Known type of proof: collected in Knapp and Silva [5] |
| Countable set whose closure is all of K | Known: Pondiczery 1944 [6], Marczewski 1947 [7] |
| Rays that split forever and end in the Cantor set | Known: the endless paths of a tree, see Kapovich and Benakli [17]; earlier use between two rings for this argument not searched for |
| People who look at themselves | Known: people and committees, as told by Hamkins [13]; here the people stand on a circle |

Three limits apply. A finite figure only illustrates the proof, since six places allow just 2⁶ = 64 rows, which can all be listed. A table with more than **c** rows cannot be drawn in the plane, although each picture in it can be defined on the circle. Whether the spiral is easier to understand than the table is untested. For some readers the table will be better, and that is as it should be. They are the same proof from two points of view.

## Test

Figures 11 and 12 show two different lists of eight rows, one as a table and one as rings. In Figure 12, ring 1 is the innermost, the blue numbers give the ring, and the numbers around the edge give the place. Each figure has a candidate for the new row underneath, with exactly one circle of the wrong size.

![Eight straight rows of small and large circles with a candidate row](../figures/fig-11-test-table.png)

Figure 11. Table. Row 1 is at the top.

![Eight numbered rings of small and large circles with a candidate row](../figures/fig-12-test-rings.png)

Figure 12. Rings. Row 1 is the innermost ring, and the blue numbers are the row numbers.

Answer these questions separately for each figure, from the picture alone:

1. Write out all eight rows, using 0 for small and 1 for large.
2. Which circles does the diagonal or spiral pick, in order from place 1 to place 8?
3. Which place in the candidate row is wrong?
4. At which places does the candidate row differ from row 5?
5. The candidate has one wrong circle. Does the diagonal argument alone still guarantee that it is not on the list? If not, which row must be checked directly?

Then answer once:

6. If the correct new row is added to an infinite list, is the list complete? Explain in two sentences.
7. Which figure made the argument easier to follow, and why?
8. What is wrong, unclear or overstated in this paper?

## References

1. Cantor, G. (1891). [Über eine elementare Frage der Mannigfaltigkeitslehre](http://www.logicmuseum.com/cantor/diagarg.htm). *Jahresbericht der Deutschen Mathematiker-Vereinigung* 1, 75–78. [English translation](https://math.stonybrook.edu/~tony/archive/336f06/cantor/cantor.html) by A. Phillips.
2. Lawvere, F. W. (1969). Diagonal arguments and cartesian closed categories. In *Category Theory, Homology Theory and their Applications II*, pp. 134–145. Springer.
3. Yanofsky, N. S. (2003). [A universal approach to self-referential paradoxes, incompleteness and fixed points](https://arxiv.org/abs/math/0305282). *Bulletin of Symbolic Logic* 9(3), 362–386.
4. McCallum, R. (2020). [Brouwer fixed point theorem as a corollary of Lawvere](https://arxiv.org/abs/2005.01563v2). Preprint, arXiv:2005.01563.
5. Knapp, C. and Silva, C. E. (2012). [The uncountability of the unit interval](https://arxiv.org/abs/1209.5119). Preprint, arXiv:1209.5119.
6. Pondiczery, E. S. (1944). Power problems in abstract spaces. *Duke Mathematical Journal* 11, 835–837. Listed at [PlanetMath](https://planetmath.org/HewittMarczewskiPondiczeryTheorem).
7. Marczewski, E. (1947). Séparabilité et multiplication cartésienne des espaces topologiques. *Fundamenta Mathematicae* 34, 127–143.
8. Cantor, G. (1872). Über die Ausdehnung eines Satzes aus der Theorie der trigonometrischen Reihen. *Mathematische Annalen* 5, 123–132.
9. Scoville, N. A. [Topology from Analysis](https://core.ac.uk/download/214261128.pdf). Classroom project with translated extracts from Cantor (1872). Ursinus College.
10. A’rabi, M.-A. and Irani, F. (2015). [About Cantor works on trigonometric series](https://arxiv.org/abs/1503.06845). Preprint, arXiv:1503.06845.
11. Cantor, G. (1878). [Ein Beitrag zur Mannigfaltigkeitslehre](https://eudml.org/doc/148353). *Journal für die reine und angewandte Mathematik* 84, 242–258.
12. Borg, P. [The Cantor set](https://www.um.edu.mt/library/oar/bitstream/123456789/24492/1/The%20cantor%20set.pdf). *The Collection* III, University of Malta.
13. Fridman, L. (host) and Hamkins, J. D. (guest) (31 December 2025). [Infinity, Paradoxes that Broke Mathematics, Gödel Incompleteness & the Multiverse](https://lexfridman.com/joel-david-hamkins/). *Lex Fridman Podcast*, episode 488. [Transcript](https://lexfridman.com/joel-david-hamkins-transcript).
14. Galilei, G. (1638). *Discorsi e dimostrazioni matematiche intorno a due nuove scienze*. Leiden: Elzevir. First Day.
15. O’Connor, J. J., and Robertson, E. F. (2002). [Infinity](https://mathshistory.st-andrews.ac.uk/HistTopics/Infinity/). MacTutor History of Mathematics Archive, University of St Andrews.
16. Kragh, H. (2014). [The true (?) story of Hilbert’s infinite hotel](https://arxiv.org/abs/1403.0059). arXiv:1403.0059.
17. Kapovich, I., and Benakli, N. (2002). [Boundaries of hyperbolic groups](https://arxiv.org/abs/math/0202286). arXiv:math/0202286. Example 2.25.
18. Koellner, P. (2013). [The Continuum Hypothesis](https://plato.stanford.edu/entries/continuum-hypothesis/). Stanford Encyclopedia of Philosophy.

**Use of AI.** The idea of showing Cantor’s argument with circles of different sizes, with a spiral linking stacked circles, with a helix taken into complex space, and with rays that spread between two circles, seen as Cantor’s fractal, is the author’s. Claude (Anthropic) proposed the ring layout, size as the digit, the map Γ, the torus model, the endless splitting of the rays and the propositions as stated here, and wrote the text and figures with the author. A second AI model reviewed a draft.
