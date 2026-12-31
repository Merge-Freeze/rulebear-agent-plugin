# Writing the statement of a ban or a requirement

Code keeps the rule or breaks it, and the statement and any steps decide which.

1. Take the convention from the request.
2. When the request names several things of one kind, find the name that developers
   already use for that kind. Use that name throughout the rule, and leave out the
   things that the request named.
3. Write a statement that says code must never break that convention. When the rule
   requires something, write the statement in the form "… must never … without …".
   When the request says only what the code may do, write the statement in the form
   "… must never … except …". It forbids everything except what the request allows. Name
   what it allows by the request's own term, and don't say what the term covers.
4. Check the statement and any steps against each of these, and rewrite them until they
   meet them all:
   - The statement states one convention.
   - The statement says what code must never do.
   - The statement says what it forbids only once.
   - A limit is a part of the statement or the steps that leaves some code out of what the
     rule forbids. Every limit comes from the request, and leaves out only harmless code,
     by the harm that `## Why` names.
   - The statement says nothing about how code avoids what it forbids.
   - The statement and the steps name what all the code that breaks the rule has in
     common, never particular things that code does or uses. A particular thing is
     something that only some of the code that breaks the rule does or uses. Naming one,
     even as an example, narrows the rule to what it names.
