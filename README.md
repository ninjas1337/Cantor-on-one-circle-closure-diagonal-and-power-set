# Cantor on one circle

**Closure, diagonal and power set**, by Sanjin Redzic

Some infinities are larger than others. When I first heard that, in [episode 488 of the Lex Fridman Podcast](https://lexfridman.com/joel-david-hamkins/) with Joel David Hamkins, I said: no way! There is only one infinity, and they are all the same. This project is how I came to understand it, on a circle.

**The purpose is not to find new mathematics. It is to understand what already exists from different points of view, because we all have different mental foundations for mathematics.** I am trying to understand Cantor on my own terms, without leaving out any of the mathematics, and with credit where credit is due.

![Eight people on a circle, each holding a picture of it, and the new picture in the middle](figures/fig-02-people-on-a-circle.png)

Think of every point on a circle as a person. Each person holds a picture of the whole circle, with every point filled or empty. Ask each one: in your own picture, are you filled or empty? Then make a new picture with the opposite of every answer. Nobody holds it. So there are more pictures of the circle than points on it.

That is Cantor's argument from 1891, in the form of the story about people and committees that Hamkins tells in the podcast. Here the people stand on a circle. The drawing shows eight people, and the paper shows that it holds for every point on the circle.

## Open it in your browser

**[Open the website](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/)**, or go straight to a page. Nothing needs to be installed.

**Read**

- [The paper](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/paper/cantor-on-one-circle.html) ([PDF](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/paper/cantor-on-one-circle.pdf))
- [Understanding Cantor's diagonal](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/notes/understanding-cantors-diagonal.html), step by step

**Try the drawings**

1. [People on a circle](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/interactive/01-people-on-a-circle.html). Everyone on the circle holds a picture of it. Ask each one about themselves and take the opposite: nobody holds the result.
2. [The picture nobody holds](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/interactive/08-the-picture-nobody-holds.html). Three people and all eight pictures. Hand them out as you like: the green one is always left over. The key to the whole argument.
3. [Rays that split forever](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/interactive/09-rays-that-split-forever.html). The jump from a list to more than any list. Let the rays split again and again, with or without gaps, and find Cantor’s fractal.
4. [Rings of different sizes](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/interactive/02-rings-of-different-sizes.html). The same argument with every picture on one page. The places where people find themselves form a spiral.
5. [From the spiral to a closed helix, in 3D](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/interactive/03-spiral-to-closed-helix-3d.html). Slide from flat to 3D: the rings grow to the same size, stand up as a torus, and the two ends of the spiral meet.
6. [Rows bent into rings](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/interactive/04-rows-bent-into-rings.html). Cantor’s table and the rings are the same thing. Pick the circles one by one, then straighten the rings.
7. [The spiral with digits](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/interactive/05-spiral-with-digits.html). The same idea with 0 and 1. Flip the digits along the spiral.
8. [A rational and an irrational step](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/interactive/06-rational-and-irrational-step.html). Points that wind towards a circle. A rational step gathers at a few points, an irrational one along the whole circle.
9. [A spiral through a stack of circles](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/interactive/07-spiral-through-a-stack.html). Turn the stack until you look along its axis, and the flat spiral appears.

## What is here

| Folder or file | Contents |
| --- | --- |
| [`index.html`](index.html) | Front page of the [website](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/) |
| [`paper/`](paper) | The paper as [Markdown](paper/cantor-on-one-circle.md), [HTML](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/paper/cantor-on-one-circle.html) and [PDF](paper/cantor-on-one-circle.pdf) |
| [`notes/`](notes) | [Understanding Cantor's diagonal](notes/understanding-cantors-diagonal.md), step by step, as Markdown and [HTML](https://ninjas1337.github.io/Cantor-on-one-circle-closure-diagonal-and-power-set/notes/understanding-cantors-diagonal.html) |
| [`interactive/`](interactive) | Nine interactive drawings, each a single HTML file |
| [`figures/`](figures) | The twelve figures, with the Python code that draws them in `figures/src/` |

GitHub shows HTML files as code, so use the links above to open them. To use everything offline, download the repository and open `index.html`.

To draw the figures again, install `numpy` and `matplotlib` and run the scripts in `figures/src/`.

## The key step

![Rays spreading from a small circle and splitting in two again and again, without gaps and with gaps](figures/fig-04-rays-that-split-forever.png)

The question behind Cantor's proof is whether every picture has a holder. Mathematicians call that *surjective*, and the answer is always no. The figure shows where the jump happens: rays that split once, even into an endless list, can still be put on a list. Rays that split forever cannot. With a gap at every split, their ends are Cantor's fractal.

## Four ideas to keep apart

![Four panels: cardinality, one more, power set and closure](figures/fig-01-four-ideas.png)

- **Cardinality** compares: do they fit?
- **One more** adds a single new member. An infinite set gets no larger from it.
- **Power set** takes all pictures at once. It is always larger.
- **Closure** adds everything a set comes arbitrarily near. Sometimes that makes it larger.

## What is known, and what is untested

All of the mathematics is known: Cantor (1891), Lawvere (1969) and others, all credited in the paper. Finding new mathematics was never the purpose. What this project offers is one more point of view. Some of the drawings were not found in a short search, but they may well exist.

- The propositions have not been checked by a mathematician.
- Some references were read only as excerpts.
- Nobody has tested whether the circle is easier to understand than the usual table. The paper ends with a test, and answers and criticism are welcome as [issues](../../issues).

## Use of AI

The idea of showing Cantor's argument with circles of different sizes, with a spiral linking stacked circles, with a helix taken into complex space, and with rays that spread between two circles, seen as Cantor's fractal, is the author's. Claude (Anthropic) proposed the ring layout, size as the digit, the map Γ, the torus model, the endless splitting of the rays and the propositions as stated in the paper, and wrote the text, figures and code with the author. A second AI model reviewed a draft.

## Licence

[MIT](LICENSE), for everything in this repository: the paper, the notes, the figures, the drawings and the code. You may use, change and share it, as long as you keep the copyright notice and the licence text.
