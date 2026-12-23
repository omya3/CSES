# CSES Tree Template Book

This book groups your eight saved CSES tree solutions into six patterns.
Pandal Hub is included as a variation of rerooting that you attempted and
want to recall. The Python templates use 1-indexed nodes.

## Recognize the question before choosing the algorithm

| What is requested? | Pattern | Representative problems |
| --- | --- | --- |
| Aggregate information inside each rooted subtree | Process children before parent | Subordinates |
| Select edges without sharing vertices | Tree DP with mutually exclusive choices | Tree Matching |
| Longest path anywhere in a tree | Combine the two longest downward branches | Tree Diameter |
| Farthest distance from every node | Distances to two diameter endpoints | Tree Distances I |
| Sum of distances from every possible source | Rerooting: compare adjacent sources | Tree Distances II, Pandal Hub |
| Many ancestor, LCA, or path-distance queries | Binary lifting | Company Queries I/II, Distance Queries |

**Read the aggregation word carefully:** *maximum* distance and *sum* of
distances are different requests. Diameter endpoints solve the former;
subtree counts and rerooting solve the latter.

On a tree, each pair has one simple path. A traversal can accumulate its
length even when edges are weighted. Dijkstra is unnecessary just to find
those distances; it is useful when competing paths must be compared.

## Recall routine

For each pattern, use this sequence:

1. Read the problem, then write the recognition clue without opening code.
2. State what each array means and derive the transition on a tiny tree.
3. Open this explanation only if stuck. Record the smallest hint needed.
4. Close it and implement in Python from a blank editor.
5. Explain the complexity and check a single node, a chain, and a star.
6. After 2 days rewrite the reasoning; after 7 days re-solve with the topic
   label hidden. Reading a solution is the first step of revision.

Record each attempt as `independent`, `needed clue`, `needed transition`,
or `needed code`, plus elapsed time. That reveals what actually needs work.

## Shared helper: parent-before-child traversal

For unweighted trees, `adj[u]` contains neighboring node IDs. This helper
returns a traversal where every parent appears before its children. Reversing
that order gives children-before-parent processing. It avoids deep recursive
calls on CSES chains of up to 200,000 nodes.

```python
def root_tree(adj, root=1):
    n = len(adj) - 1
    parent = [0] * (n + 1)
    depth = [0] * (n + 1)
    order = [root]
    for u in order:
        for v in adj[u]:
            if v == parent[u]:
                continue
            parent[v] = u
            depth[v] = depth[u] + 1
            order.append(v)
    return parent, depth, order
```

The loop deliberately reads the nodes appended to `order`. Skipping only
the parent is sufficient because the input is a tree; a general graph needs
visited tracking. Every snippet below is in this book, so you can revise
without opening another file.

## 1. Subtree aggregation

**Problem:** [Subordinates](https://cses.fi/problemset/task/1674/). Given a
company hierarchy, count all employees below each person, not just direct
reports. Your saved solution is `1_subordinates.cpp` in this folder.

**State:** `size[u]` counts nodes in the subtree rooted at `u`, including `u`.
Each child contributes a disjoint group, so add their subtree sizes.

```text
         1
        / \
       2   3
      / \
     4   5

size[4]=size[5]=size[3]=1
size[2]=1+1+1=3
size[1]=1+3+1=5
subordinates[u] = size[u]-1
```

```python
def count_subordinates(adj):
    parent, _, order = root_tree(adj)
    size = [1] * len(adj)
    for u in reversed(order):
        if parent[u] != 0:
            size[parent[u]] += size[u]
    return [size[u] - 1 for u in range(1, len(adj))]
```

**Order:** Child totals must be ready before adding them to the parent.
**Complexity:** `O(n)` time and space.
**Common bugs:** Counting only immediate children; forgetting to exclude
the employee themself; processing the parent before child totals are ready.

**Variation clue:** Replace each node's contribution `1` with a value, such
as visitors `c[u]`, and the same aggregation computes subtree visitor totals.

## 2. Tree DP: choose at most one child edge

**Problem:** [Tree Matching](https://cses.fi/problemset/task/1130/). Select as
many edges as possible, with no shared endpoints. Your `2_tree_matching.cpp`
uses a bottom-up greedy method. These two DP states give a reusable way to
derive the decision as well.

**States:** Within `u`'s subtree, `free[u]` is the best matching when `u`
is not matched to a child. `best[u]` is the best matching with no restriction
on whether `u` is matched to one child. Neither state includes a parent edge.

First allow each child to choose its own best matching:

```text
base = sum(best[v]) over children v
free[u] = base

If selecting edge (u,v):
  keep other children's best choices
  replace best[v] with free[v], so v is available
  add the selected edge

candidate = base - best[v] + free[v] + 1
best[u] = max(base, all such candidates)
```

```python
def maximum_tree_matching(adj):
    parent, _, order = root_tree(adj)
    free = [0] * len(adj)
    best = [0] * len(adj)
    for u in reversed(order):
        children = [v for v in adj[u] if parent[v] == u]
        base = sum(best[v] for v in children)
        free[u] = best[u] = base
        for v in children:
            best[u] = max(best[u], base - best[v] + free[v] + 1)
    return best[1]
```

**Example:** On `1--2--3--4`, selecting `(1,2)` and `(3,4)` gives `2`.
Selecting `(2,3)` prevents both neighboring edges and gives only `1`.
**Base:** A leaf has both states `0`. **Complexity:** `O(n)` time and space.
**Common bug:** Adding several incident child edges at `u`; only one can
use its endpoint. This is why you maximize over candidates, not sum them.

## 3. Diameter: combine two branches

**Problem:** [Tree Diameter](https://cses.fi/problemset/task/1131/). Find the
longest path between any two nodes. See your `3_tree_diameter.cpp`.

**State:** `height[u]` is the longest downward path length from `u`.
For every child, its branch length from `u` is `1+height[v]`. A path whose
highest node is `u` can use at most two different child branches.

```text
branch length 3 -> u <- branch length 2
path through u = 3+2 = 5
height[u] = 3                 (one branch to return to its parent)
```

```python
def tree_diameter(adj):
    parent, _, order = root_tree(adj)
    height = [0] * len(adj)
    answer = 0
    for u in reversed(order):
        first = second = 0
        for v in adj[u]:
            if parent[v] != u:
                continue
            branch = 1 + height[v]
            if branch > first:
                first, second = branch, first
            elif branch > second:
                second = branch
        height[u] = first
        answer = max(answer, first + second)
    return answer
```

**Complexity:** `O(n)` time and space.
**Common bugs:** Mixing node counts and edge lengths; returning the sum of
both branches as a height (the parent can extend only one). A single node
has diameter `0`. For nonnegative weighted edges, use `w+height[v]`.

## 4. Maximum distance: two diameter endpoints

**Problem:** [Tree Distances I](https://cses.fi/problemset/task/1132/). For
every node, find its distance to the farthest node. See `4_tree_distance_1.cpp`.

Find a diameter endpoint `A` by traversing from any node. Traverse from
`A` to find the other endpoint `B` and distances `distA`. Traverse from
`B` to get `distB`. For each `u`, the answer is `max(distA[u],distB[u])`.

```text
A -------- u ------------ B
           |               diameter endpoints
           x

For every u, at least one endpoint of this diameter is farthest from u.
```

Why can an off-path branch not beat both endpoints? Project `u` and a
candidate `x` onto the diameter. If `x`'s branch were too long relative to
either end, the path from `x` to the other end would exceed the diameter.
Those bounds ensure one of `A` or `B` is at least as far from `u` as `x`.
This property holds for trees with nonnegative edge lengths.

```python
def distances_from(adj, source):
    dist = [-1] * len(adj)
    dist[source] = 0
    order = [source]
    for u in order:
        for v in adj[u]:
            if dist[v] == -1:
                dist[v] = dist[u] + 1
                order.append(v)
    return dist

def farthest_distances(adj):
    nodes = range(1, len(adj))
    initial = distances_from(adj, 1)
    a = max(nodes, key=lambda u: initial[u])
    dist_a = distances_from(adj, a)
    b = max(nodes, key=lambda u: dist_a[u])
    dist_b = distances_from(adj, b)
    return [max(dist_a[u], dist_b[u]) for u in nodes]
```

**Complexity:** Three linear traversals: `O(n)` time and space.
**Common bug:** Using this maximum-distance result to answer a sum-distance
question. A maximum does not tell you how all distances add together.

## 5. Sum of distances: rerooting

**Problem:** [Tree Distances II](https://cses.fi/problemset/task/1133/). For
each possible source node, sum distances to every node. Your solution is
`5_tree_distance_2.cpp`. Pandal Hub extends it with visitors and road lengths.

**Recognition clue:** You need the same aggregate for every possible root.
A separate traversal from each root costs `O(n^2)`. Instead, calculate it
for one root, then derive the change when moving to an adjacent root.

### Derive the change across one edge

Root the tree initially at `1`. Let `v` be a child of `u`, and let `S` be
the number of nodes in `v`'s subtree. Remove edge `(u,v)` mentally:

```text
  outside v's subtree                inside v's subtree
       n-S nodes                             S nodes
          [u] --------------------- [v]
                    edge length 1

Move the source u -> v:
  outside nodes: each becomes 1 farther  -> +(n-S)
  inside nodes:  each becomes 1 closer   -> -S

F[v] = F[u] + (n-S) - S = F[u] + n - 2*S
```

**First pass:** Get subtree sizes and `F[1]=sum(depth[u])`.
**Second pass:** Process parents before children with the formula above.

### Generalize to Pandal Hub

Now `c[x]` visitors at node `x` each contribute its distance. Define
`C=sum(c[x])` and `S=sum(c[x])` over `v`'s subtree. Moving across an edge
of length `w` gives:

```text
outside visitors C-S each become w farther  -> +w*(C-S)
inside visitors S each become w closer      -> -w*S

load[v] = load[u] + w*(C - 2*S)
```

The structural pattern stays the same: replace subtree node counts with
subtree visitor totals, and replace a unit distance change with `w`.

```text
Screenshot example, moving source 3 -> 4:
  edge length w=3, total visitors C=14
  node 4's subtree has S=1 visitor

  13 visitors farther: +13*3 = +39
   1 visitor closer:    -1*3 =  -3
  load[4] = load[3]+36 = 14+36 = 50
```

### Python template: one solution for both versions

Here `adj[u]` contains `(neighbor, edge_length)` pairs, and `visitors` is
1-indexed with a dummy value at index `0`. For Tree Distances II use all
visitor counts `1` and edge lengths `1`.

```python
def all_weighted_distance_sums(adj, visitors):
    n = len(adj) - 1
    parent = [0] * (n + 1)
    edge_to_parent = [0] * (n + 1)
    distance = [0] * (n + 1)
    order = [1]

    for u in order:
        for v, w in adj[u]:
            if v == parent[u]:
                continue
            parent[v] = u
            edge_to_parent[v] = w
            distance[v] = distance[u] + w
            order.append(v)

    mass = visitors.copy()
    for u in reversed(order):
        if parent[u] != 0:
            mass[parent[u]] += mass[u]

    total = mass[1]
    load = [0] * (n + 1)
    load[1] = sum(visitors[u] * distance[u] for u in order)
    for v in order[1:]:
        u = parent[v]
        w = edge_to_parent[v]
        load[v] = load[u] + w * (total - 2 * mass[v])
    return load

# Pandal Hub: break both minimum and maximum ties by smallest node ID.
# load = all_weighted_distance_sums(adj, visitors)
# nodes = range(1, len(adj))
# best = min(nodes, key=lambda u: (load[u], u))
# worst = max(nodes, key=lambda u: (load[u], -u))
# print(load[best], best)
# print(load[worst], worst)
```

**Complexity:** `O(n)` time and space. Python integers can hold the weighted
sum; in C++ use 64-bit integers for products and totals under these limits.
**Common bugs:** Counting nodes instead of visitors; forgetting `w`;
reversing closer/farther signs; using the current root's side ambiguously
(keep subtree definitions from the original root); forgetting tie rules.
Use the screenshot's stated `load=sum(c[v]*dist(h,v))`. Although its prose
mentions returning from the hub, its formula and example omit a factor of
two; follow the defined output quantity.

### Recall check before opening this code again

Draw an edge separating visitor totals `5` and `9`, with length `2`.
If the source moves toward the side with `5` visitors, derive the change.
It is `+9*2-5*2=+8`. You should be able to derive this without recalling
the final formula first.

## 6. Many queries: binary lifting and LCA

**Problems:** [Company Queries I](https://cses.fi/problemset/task/1687/),
[Company Queries II](https://cses.fi/problemset/task/1688/), and
[Distance Queries](https://cses.fi/problemset/task/1135/).
Your saved files are `6_company_queries.cpp`, `7_company_queries_2.cpp`,
and `8_distance_queries.cpp`. Existing C++ drivers also live in `../templates`.

**Recognition clue:** Repeatedly walk up a parent chain, or answer many
queries about ancestors and paths. Precompute jumps of lengths `1,2,4,8,...`.

```text
up[j][u] = u's ancestor 2^j edges above
up[j][u] = up[j-1][ up[j-1][u] ]

13th ancestor = jumps of 8 + 4 + 1 edges
```

For LCA, first lift the deeper node to the same depth. If the nodes now
coincide, that is the answer. Otherwise, from the largest jump downward,
lift both only when their resulting ancestors differ. This keeps both
below the LCA. At the end, their immediate parent is the LCA.

```text
           L = LCA(a,b)
          / \
         a   b

distance(a,b) = depth[a] + depth[b] - 2*depth[L]
Subtract the root-to-L part twice: it belongs to neither arm of a->b.
```

```python
def lifting_table(adj):
    parent, depth, _ = root_tree(adj)
    n = len(adj) - 1
    levels = max(1, n.bit_length())
    up = [parent.copy()]
    for j in range(1, levels):
        previous = up[j - 1]
        up.append([previous[previous[u]] for u in range(n + 1)])
    return up, depth

def kth_ancestor(u, k, up, depth):
    if k > depth[u]:
        return -1
    bit = 0
    while k:
        if k & 1:
            u = up[bit][u]
        k >>= 1
        bit += 1
    return u

def lca(a, b, up, depth):
    if depth[a] < depth[b]:
        a, b = b, a
    a = kth_ancestor(a, depth[a] - depth[b], up, depth)
    if a == b:
        return a
    for j in range(len(up) - 1, -1, -1):
        if up[j][a] != up[j][b]:
            a, b = up[j][a], up[j][b]
    return up[0][a]

def path_distance(a, b, up, depth):
    common = lca(a, b, up, depth)
    return depth[a] + depth[b] - 2 * depth[common]
```

**Complexity:** `O(n log n)` preparation and space; `O(log n)` per query.
**Common bugs:** Returning `0` instead of the requested `-1` for a missing
ancestor; using too few levels; twin-lifting before equalizing depths.
For weighted distances, retain edge-count depth for leveling, but replace
depth with root-distance sums in the final distance formula.

## Start with these recall tasks

1. Re-solve Tree Distances II, using a blank Python file.
2. Derive the weighted change, then retry Pandal Hub. State the subtree
   visitor total and initial root cost before writing either pass.
3. On a later session, hide the recognition table and distinguish these
   requests: farthest node, total distance, kth ancestor, maximum matching.
4. Mix one previously solved graph problem into the next session so tree
   practice does not provide the algorithm name in advance.

Success means you can explain why the method fits, derive its state change,
implement it without a solution open, and apply one changed condition.
