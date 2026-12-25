# Writing the statement of a ban or a requirement

Code keeps the rule or breaks it, and the statement alone decides which.

1. Take the convention from the request, and keep what it covers.
2. When the request names several things of one kind, find the name that developers
   already use for that kind. Use that name in the statement, and leave out the things
   that the request named.
3. Write a statement that says code must never break that convention. When the rule
   requires something, write the statement in the form "… must never … without …".
4. Check the statement against each of these, and rewrite it until it meets them all:
   - The statement states one convention.
   - The statement has no clause for code that the convention doesn't decide.
   - The statement says what code must never do.
   - The statement says what it forbids only once.
   - A limit is a part of the statement that leaves some code out of what it forbids.
     Every limit in the statement leaves out only harmless code, by the harm that
     `## Why` names.
   - The statement says nothing about how code avoids what it forbids.
   - The statement says nothing about why the convention exists or what happens when
     code breaks the rule. It has no clause that gives a cause or a purpose, and none
     that says what follows from code breaking the rule, such as what the program then
     does or what it causes. Those go in `## Why`.
   - The statement names what all the code that breaks the rule has in common, never
     particular things that code does or uses. A particular thing is something that only
     some of the code that breaks the rule does or uses. Naming one, even as an example,
     narrows the rule to what it names.
   - The statement writes every relative pronoun that a phrase needs.
   - Where a pronoun could mean more than one noun, the statement writes the noun.

When idiomatic code breaks the statement, or the statement decides a case wrongly or for
the wrong reason, reword what the statement says the code that breaks the rule has in
common until it decides that case rightly. Never add a clause that lets the case's code
keep the rule, or an example or the case's code to the rule file: either fits the rule
to that one case, and the rule still decides other code like it wrongly.
