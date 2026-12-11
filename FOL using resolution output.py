1. CONJUNCTIVE NORMAL FORM (CNF) CLAUSES

a. ~food(x) OR likes(John, x)
b. food(Apple)
c. food(vegetables)
d. ~eats(y, z) OR killed(y) OR food(z)
e. eats(Anil, Peanuts)
f. alive(Anil)
g. ~eats(Anil, w) OR eats(Harry, w)
h. killed(g) OR alive(g)
i. ~alive(k) OR ~killed(k)
j. ~likes(John, Peanuts) [Negated Conclusion]

2. RESOLUTION PROCESS

 ~likes(John, Peanuts)
       OR
~food(x) OR likes(John, x)
Unification: {Peanuts/x}
Resolvent: ~food(Peanuts)

 ~food(Peanuts)
       OR
~eats(y, z) OR killed(y) OR food(z)
Unification: {Peanuts/z}
Resolvent: ~eats(y, Peanuts) OR killed(y)

 ~eats(y, Peanuts) OR killed(y)
       OR
eats(Anil, Peanuts)
Unification: {Anil/y}
Resolvent: killed(Anil)

 killed(Anil)
       OR
~alive(k) OR ~killed(k)
Unification: {Anil/k}
Resolvent: ~alive(Anil)

 ~alive(Anil)
       OR
alive(Anil)
Unification: {}
Resolvent: { } (Empty Clause - Contradiction!)

Hence proved: Query is TRUE.
