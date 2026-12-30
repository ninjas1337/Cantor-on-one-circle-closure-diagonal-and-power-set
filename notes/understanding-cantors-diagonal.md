# Understanding Cantor’s diagonal

Sanjin Redzic · 29 December 2026

The diagonal is a recipe. Hand it any list of numbers, and it builds a number that is not on that list. Because it works on every list, no list can be complete. None of this is new mathematics. The purpose is to understand what already exists from one more point of view, because we all have different mental foundations for mathematics.

## Think of it as a game

You claim to have a list of every number between 0 and 1. You show me the list. I have to name a number you missed.

I don’t need to be clever, and I don’t need to search. I build my number one digit at a time, and I use each digit to rule out one line of your list:

- My 1st digit is different from the 1st digit of your 1st number.
- My 2nd digit is different from the 2nd digit of your 2nd number.
- My 3rd digit is different from the 3rd digit of your 3rd number.
- And so on, forever.

## Do one by hand

My rule: if the digit I look at is 4, I write 5. Otherwise I write 4.

Every number between 0 and 1 can be written as a decimal that never ends. One half is 0.5, which is the same as 0.50000… with zeros forever. “Digit 1” means the first digit after the decimal point, “digit 2” the second, and so on.

| Line | Your number | Written as a decimal | Digit I look at | I write |
| --- | --- | --- | --- | --- |
| 1 | 1/2 | 0.**5**0000… | Digit 1, which is 5 | 4 |
| 2 | 1/3 | 0.3**3**333… | Digit 2, which is 3 | 4 |
| 3 | 2^(1/2) − 1 | 0.41**4**21… | Digit 3, which is 4 | 5 |
| 4 | π − 3 | 0.141**5**9… | Digit 4, which is 5 | 4 |
| 5 | e − 2 | 0.7182**8**… | Digit 5, which is 8 | 4 |

My number starts 0.44544. The bold digits run down the diagonal, which is where the name comes from.

Could my number be on line 3? No, because the 3rd digit is different. Could it be on line 5,000,000? No, because digit number 5,000,000 is different. Whichever line you point to, I can tell you exactly where we differ.

## Why the diagonal

I need one digit for each line, and never the same digit twice. The diagonal is the simplest way to arrange that: line n gets digit n.

If I used digit 1 for every line, it would have to differ from all your first digits at once. With ten or more lines, that can be impossible. The diagonal gives each line its own digit, so the choices never collide.

In your ring picture, the spiral does the same job. It crosses each ring once, at a new place each time.

## “Then I’ll just add your number to my list”

You can. Now you have a new list, and I run the same recipe on it. Out comes another missing number.

I haven’t found one hole that you can patch. I have a machine that finds a hole in whatever you show me.

## The trap: lots in between

It is tempting to say that there are more irrational numbers because infinitely many of them lie between 1 and 2. That can’t be the reason, because the same is true of the fractions.

|  | Fractions (rationals) | Irrationals |
| --- | --- | --- |
| Infinitely many between 1 and 2? | Yes | Yes |
| More between any two of them? | Yes | Yes |
| Can all of them be put on one list? | **Yes** | **No** |

Only the last line separates them. The fractions between 0 and 1 can be listed by the size of the bottom number: 1/2, 1/3, 2/3, 1/4, 3/4, 1/5, 2/5, and so on. Every fraction turns up sooner or later.

So size is not about how tightly the numbers are packed. It is about whether a list can catch them all.

The irrationals are not more numerous than the real numbers either, since they are part of them. The two sets are the same size. The irrationals outnumber the *fractions*.

## Why doesn’t the diagonal break the list of fractions?

Run the recipe on the complete list of fractions. You still get a number that is not on the list. But every fraction *is* on the list, so your new number cannot be a fraction. It must be irrational.

Nothing is broken. The recipe always gives a number that is missing from the list. The question is what kind of number it is:

- **A list of all fractions:** the new number is not a fraction, so the list of fractions was complete after all.
- **A list claimed to hold all real numbers:** the new number is a real number, so the list was not complete.

This is the step most people miss. The diagonal defeats a list only when the new object is the kind of thing the list promised to contain.

## The same idea, one level up

A colouring of a circle paints every point black or white. Suppose each point of the circle is given a colouring of its own. Build a new one like this: at each point, look at the colouring that belongs to that point, see what colour it has right there, and paint the opposite.

The new colouring differs from every point’s colouring, at that very point. So the points cannot cover all the colourings. There are more colourings of the circle than points on it.

There is no list this time, because the points cannot be listed. The recipe is still the same: give each item its own place, and differ there.

## Check yourself

Try these before you read the answers.

1. Your list is all 0s on every line. What number does the recipe give with the 4 and 5 rule?
2. I say my number is on your list, at line 12. How do you prove me wrong with one digit?
3. Why doesn’t the diagonal prove that the whole numbers 1, 2, 3, … can’t be listed?
4. Finish this sentence: “The irrationals are a bigger infinity than the fractions because …”

### Answers

1. 0.4444…, which is 4/9. It is not on the list, since every line says 0.
2. Look at digit 12. It was chosen to be different from digit 12 on line 12.
3. The recipe gives an endless string of digits. A whole number has only finitely many digits, so the result is not a whole number, and nothing is missing from the list.
4. “… the fractions can all be put on one list, and the irrationals can’t.” If they could, you could merge the two lists by taking turns and get a list of all real numbers, which the diagonal rules out.

If you can explain answer 3 to someone else, you understand the diagonal.

## A small detail

I use 4 and 5 because some numbers can be written in two ways, such as 0.5000… and 0.4999…. Two different strings of digits could then be the same number. A number made only of 4s and 5s has just one way of being written, so the problem never comes up.

## Sources

- Cantor, G. (1891). Über eine elementare Frage der Mannigfaltigkeitslehre. *Jahresbericht der Deutschen Mathematiker-Vereinigung* 1, 75–78. [English translation](https://math.stonybrook.edu/~tony/archive/336f06/cantor/cantor.html) by A. Phillips. Cantor used two symbols, m and w, where this page uses digits.
- The ring picture is Figure 7 in [Cantor on one circle](../paper/cantor-on-one-circle.md).
