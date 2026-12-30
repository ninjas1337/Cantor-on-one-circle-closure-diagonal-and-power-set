# Cantor on one circle

**Closure, diagonal and power set**, by Sanjin Redzic

Some infinities are larger than others. When I first heard that, in [episode 488 of the Lex Fridman Podcast](https://lexfridman.com/joel-david-hamkins/) with Joel David Hamkins, I said: no way! There is only one infinity, and they are all the same. This project is how I came to understand it, on a circle.

![Eight people on a circle, each holding a picture of it, and the new picture in the middle](figures/fig-02-people-on-a-circle.png)

Think of every point on a circle as a person. Each person holds a picture of the whole circle, with every point filled or empty. Ask each one: in your own picture, are you filled or empty? Then make a new picture with the opposite of every answer. Nobody holds it. So there are more pictures of the circle than points on it.

That is Cantor's argument from 1891. The drawing shows eight people, and the paper shows that it holds for every point on the circle.

## What is here

| Folder or file | Contents |
| --- | --- |
| [`index.html`](index.html) | Front page with links to everything below |
| [`paper/`](paper) | The paper as [Markdown](paper/cantor-on-one-circle.md), HTML and [PDF](paper/cantor-on-one-circle.pdf) |
| [`notes/`](notes) | [Understanding Cantor's diagonal](notes/understanding-cantors-diagonal.md), step by step, as Markdown and HTML |
| [`interactive/`](interactive) | Seven interactive drawings, each a single HTML file |
| [`figures/`](figures) | The ten figures, with the Python code that draws them in `figures/src/` |

GitHub shows HTML files as code. To use the drawings, download the repository and open `index.html` in a browser. Nothing needs to be installed.

To draw the figures again, install `numpy` and `matplotlib` and run the scripts in `figures/src/`.

## Four ideas to keep apart

![Four panels: cardinality, one more, power set and closure](figures/fig-01-four-ideas.png)

- **Cardinality** compares: do they fit?
- **One more** adds a single new member. An infinite set gets no larger from it.
- **Power set** takes all pictures at once. It is always larger.
- **Closure** adds everything a set comes arbitrarily near. Sometimes that makes it larger.

## What is new, and what is not

The mathematics is known: Cantor (1891), Lawvere (1969) and others, all listed in the paper. What may be new is the way of picturing it. Only a short search has been done, so earlier versions may exist.

- The propositions have not been checked by a mathematician.
- Some references were read only as excerpts.
- Nobody has tested whether the circle is easier to understand than the usual table. The paper ends with a test, and answers and criticism are welcome as [issues](../../issues).

## Use of AI

The idea of showing Cantor's argument with circles of different sizes, with a spiral linking stacked circles, and with a helix taken into complex space, is the author's. Claude (Anthropic) proposed the ring layout, size as the digit, the map Γ, the torus model and the propositions as stated in the paper, and wrote the text, figures and code with the author. A second AI model reviewed a draft.

## Licence

[MIT](LICENSE), for everything in this repository: the paper, the notes, the figures, the drawings and the code. You may use, change and share it, as long as you keep the copyright notice and the licence text.
