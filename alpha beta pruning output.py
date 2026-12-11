Enter total depth of the game tree: 3
Start root as MAX or MIN? (MAX/MIN): MAX
Enter number of children for Root (Depth 0): 2
Enter number of children for Root->C1 (Depth 1): 2
Enter number of children for Root->C1->C1 (Depth 2): 2
Enter leaf value for Root->C1->C1->C1: 3
Enter leaf value for Root->C1->C1->C2: 5
Enter number of children for Root->C1->C2 (Depth 2): 2
Enter leaf value for Root->C1->C2->C1: 6
Enter leaf value for Root->C1->C2->C2: 9
Enter number of children for Root->C2 (Depth 1): 2
Enter number of children for Root->C2->C1 (Depth 2): 2
Enter leaf value for Root->C2->C1->C1: 1
Enter leaf value for Root->C2->C1->C2: 2
Enter number of children for Root->C2->C2 (Depth 2): 2
Enter leaf value for Root->C2->C2->C1: 0
Enter leaf value for Root->C2->C2->C2: -1

Optimal Root Value: 5
Optimal Path: Root -> Root->C1 -> Root->C1->C1 -> Root->C1->C1->C2
Pruned Branches: [('Root->C2', 'Root->C2->C2'), ('Root->C1->C2', 'Root->C1->C2->C2')]
