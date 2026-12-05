# CMPS 2200 Assignment 6
## Answers

**Name:**_________________________


Place all written answers from `assignment-06.md` here for easier grading.


**1. Shortest shortest paths**

- **1b. (2 pts)** Work and span of `shortest_shortest_path`

Iterating with constant work over $n$ vertices, $W(n) = O(n)$

The longest dependent chain is the iterations over those $n$ vertices, $S(n) = O(n)$

**3. Improving Dijkstra**

- **3a. (4 pts)** What is the maximum
depth of a $d$-ary heap?

It is $log{_d}{V}$ rounded down

It is rounded down because it will not be an even integer if the last row is incomplete, and the top counts as depth 0

- **3b. (4 pts)** What is the work done by
`delete-min` and `insert` operations in a $d$-ary heap?

`insert` adds one to the bottom in constant work, then swaps up through $log{_d}{V}$ levels; $W(n) = O(logn)$

`delete-min` removes a leaf in constant work, but has to make comparisons to find the min at each level as it swaps through; $W(n) = O(dlogn)$


- **3c. (5 pts)** What is the work done by Dijkstra's algorithm using a $d$-ary heap?

Since `delete-min` now has to find the min out of $d$ childrean leaves, adding an additonal factor resulting in $W(n) = O((E+d|V|)log|V|)$

- **3d. (6 pts)** What value of $d$ yields an overall running time of $O(|E|)$?

The numder is $|E|/|V|$; the log bases in the algorithm are $d$, so the big $O$ simplifies out to $O(|E|)$

**4. Spanning trees**

- **4a. (3 pts)** Is a solution to MST guaranteed to be a solution to MMET?

No, MMET could choose a combination of edges of weights 2-2-2-2-2 when there was an option of less total weight like 1-1-1-1-3

- **4b. (3 pts)** Describe algorithm for next best MST.

For each edge in the MST, remove it from the original tree and find the MST of that new tree

Compare the new MSTs after removing each edge and choose the smallest

- **4c. (2 pts)** What is the work of your algorithm?

Our MST algorithm had a work of $O(|E|log|V|)$ since an MST has $V-1$ edges, and my algorithm finds an MST for all of them $W(n) = O(|V-1||E|log|V-1|)$
