---
title: "Part II Catalog — Computational Geometry"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 17
tags: [book-notes, algorithms, algorithm-design-manual, catalog-reference]
status: done
---

# Chapter 17 — Catalog: Computational Geometry

> [!note] What this note is
> This is a **Part II catalog reference note**, not a full-recipe chapter unit. Part II of *The Algorithm Design Manual* catalogs roughly 75 reference problems across chapters 15–21; per this project's scoping decision, each top-level catalog chapter gets ONE compact reference note here rather than a full-recipe note per individual problem. Each entry below captures the problem's one-line definition, input/output, the book's real discussion (applications, algorithms, complexity results), its own cross-references, and implementation pointers — enough to recognize the problem in the wild and know where to go next, not a standalone tutorial.

Skiena frames computational geometry as a maturing field driven by graphics, CAD/CAM, and scientific computing. Recommended general texts: de Berg et al. ("the three Marks," the best theory intro), O'Rourke (*Computational Geometry in C*, the best practical/implementation-focused intro, with free C/Java code), Preparata & Shamos (older but strong on hulls/Voronoi/intersection), and Goodman & O'Rourke's survey collection. **CGAL** (C++, comprehensive, free) and **LEDA** (C++, easier to learn, less complete) are the two libraries that recur across nearly every entry below — check them before writing anything from scratch.

### 17.1 Robust Geometric Primitives
**Definition**: Correctly and stably answer basic geometric questions (point-line position, segment intersection) that are deceptively easy to get wrong.
**Input/Output**: A point p and line/segment l, or two segments l1, l2 → does p lie above/below/on l? Do l1 and l2 intersect?
**Key facts / practical notes**
- Two distinct hazards: *degeneracy* (annoying special cases — collinear points, concurrent lines, intersections at endpoints) and *numerical instability* (floating-point overflow/precision loss).
- Three ways to handle degeneracy: ignore it (crashes on real/grid-sampled data), fake it (randomly/symbolically perturb points to break ties), deal with it (write explicit case-handling code — correct but labor-intensive).
- Three ways to handle numerical stability: integer arithmetic (simplest, best when feasible), double-precision floats (keep inputs single-precision, intermediate computations double), arbitrary-precision arithmetic (certainly correct, orders of magnitude slower).
- Core primitives to build everything else on: triangle area via the determinant formula (generalizes to d! × volume of a d-simplex); above/below/on test via the sign of a triangle's signed area; in-circle test via a 4×4 determinant (used throughout Delaunay triangulation).
- Recommendation: base applications on a small, carefully-tested primitive set rather than ad hoc per-case geometry code.
**Related problems**: [[#17.8 Intersection Detection|Intersection Detection]], [[#17.15 Maintaining Line Arrangements|Maintaining Line Arrangements]].
**Implementation pointers**: CGAL and LEDA (complete primitive sets in C++); O'Rourke's *Computational Geometry in C* implementations (exposition-grade); the Core Library (machine/arbitrary-precision/guaranteed accuracy API); Shewchuk's robust primitives code.

### 17.2 Convex Hull
**Definition**: Find the smallest convex shape enclosing a point set.
**Input/Output**: Set S of n points in d dimensions → smallest convex polygon/polyhedron containing all points of S.
**Key facts / practical notes**
- "The most important elementary problem in computational geometry, just as sorting is ... in combinatorial algorithms" — a near-universal preprocessing step (e.g., point-set diameter is always between two hull vertices, found via rotating calipers after hull construction).
- 2D and 3D have simple O(n log n) algorithms; higher dimensions need gift-wrapping, which can blow up to O(n^⌊d/2⌋+1) — use a library rather than rolling your own above 3D.
- Graham scan (O(n log n), sort by angle around a base point, maintain convexity by deleting non-convex chains) is the standard planar algorithm; 2D gift-wrapping / Jarvis march runs in O(nh) where h = hull size, useful only when h is known to be small.
- A reduction from sorting to convex hull (via points on a parabola) proves an Ω(n log n) lower bound — convex hull is provably as hard as sorting.
- Filtering trick: the leftmost/rightmost/topmost/bottommost points must be on the hull, so a quick linear pass can discard most interior points before running the full algorithm on randomly-distributed data.
- Dual problem: intersecting n half-spaces containing the origin in d dimensions is dual to computing a convex hull of n points — same algorithms apply (see §17.15 duality).
**Related problems**: Sorting (Ch. 4), [[#17.4 Voronoi Diagrams|Voronoi Diagrams]].
**Implementation pointers**: CGAL and LEDA (full suites, 2D/3D/arbitrary-D); Qhull (C, 2–8 dimensions, also does Delaunay/Voronoi/half-space intersection, widely used in science); O'Rourke's Graham scan (C/Java); Clarkson's Hull (alpha-shapes too); Avis's lrs (reverse-search vertex enumeration for large output).

### 17.3 Triangulation
**Definition**: Partition a point set or polygon's interior into triangles (or tetrahedra in 3D).
**Input/Output**: A set of points or a polyhedron → a triangulation of the interior.
**Key facts / practical notes**
- Core applications: finite element analysis, computer graphics, and surface/function interpolation (triangulate sampled height points, then interpolate within each triangle).
- Point-set triangulation reduces to: build the convex hull, then carve up the interior — a sort-and-insert approach runs in O(n log n).
- Quality matters more than existence: naive fan triangulations create skinny triangles; the **Delaunay triangulation** minimizes the maximum angle, is dual to the Voronoi diagram, and is the default "quality triangulation" choice, buildable in O(n log n).
- Local improvement via **edge-flip**: any internal edge shared by two triangles forming a convex quadrilateral can be swapped for the other diagonal — repeatedly removing non-Delaunay edges converges to the Delaunay triangulation from any starting triangulation.
- 3D is harder: tetrahedralizing certain polyhedra without extra (Steiner) vertices is impossible, and deciding whether one exists without them is NP-complete.
- Constrained Delaunay triangulation handles required boundary/obstacle edges; minimum-weight triangulation (shortest total edge length) is NP-complete, but solvable by O(n³) dynamic programming for convex polygons.
**Related problems**: [[#17.4 Voronoi Diagrams|Voronoi Diagrams]], [[#17.11 Polygon Partitioning|Polygon Partitioning]].
**Implementation pointers**: Triangle (Shewchuk's C code — "the first thing I would try," does Delaunay/constrained/quality-conforming); Fortune's Sweep2 (C, sweepline Delaunay + Voronoi); QMG, CGAL, LEDA; Qhull (high-D Delaunay via convex hull duality).

### 17.4 Voronoi Diagrams
**Definition**: Partition space into regions of closest influence around each of a set of sites.
**Input/Output**: Set S of points p1,...,pn → decomposition of space into per-point regions of nearest-influence.
**Key facts / practical notes**
- Surprisingly broad application set: nearest-neighbor search (locate the cell containing the query), facility location (new site farthest from existing ones is always at a Voronoi vertex), largest empty circle (centered at a Voronoi vertex), path planning (safest route through obstacles follows Voronoi edges), and Delaunay triangulation (its dual).
- Each edge is a segment of a perpendicular bisector between two sites.
- Two construction approaches: randomized incremental (conceptually simple, add one site at a time) and **Fortune's sweepline algorithm** (optimal Θ(n log n), robust implementations widely available — "the method of choice").
- Elegant dimension-lifting trick: projecting d-dimensional sites onto a (d+1)-dimensional paraboloid and taking the convex hull, then projecting back, yields the Delaunay triangulation / Voronoi diagram — the standard way to build Voronoi diagrams in higher dimensions via convex-hull code.
- Variants: non-Euclidean metrics (e.g., travel-time instead of straight-line distance), power diagrams (unequal site "strength," e.g., radio transmitter power), kth-order and furthest-site diagrams (regions sharing the same k closest/furthest points).
**Related problems**: [[#17.5 Nearest Neighbor Search|Nearest Neighbor Search]], [[#17.7 Point Location|Point Location]], [[#17.3 Triangulation|Triangulation]].
**Implementation pointers**: Fortune's Sweep2 (C, the simple go-to for 2D); CGAL and LEDA (2D/3D, C++); Qhull and Clarkson's Hull (higher-dimensional and furthest-site, via convex hull).

### 17.5 Nearest Neighbor Search
**Definition**: Find the closest point to a query point among a fixed point set.
**Input/Output**: Set S of n points in d dimensions, query point q → the point in S closest to q.
**Key facts / practical notes**
- Classic applications: emergency-dispatch (closest firehouse), nearest-neighbor classification (label a new point by its closest labeled neighbor — used widely even in high dimensions, e.g., vector-quantization image compression on 64-dimensional pixel tiles).
- Small data (n≲100) or rare queries: brute-force linear scan is simplest and fine.
- Moderate dimensions (even the plane, up to ~20D): **kd-trees** perform well; above ~20D they degenerate toward linear search because high-dimensional spheres fill vanishingly little of their bounding cube's volume ("curse of dimensionality").
- 2D exact structure: Voronoi diagram — nearest neighbor of q = data point owning the Voronoi cell containing q.
- Approximate high-D search is far more tractable than exact: dimension-reduction via random projection onto O(log n/ε²) dimensions preserves nearest-neighbor distance to within (1+ε); randomized kd-tree search with query perturbation + repeated trials is a complementary heuristic that trades compute time for answer quality.
- The nearest-neighbor graph is a subgraph of the Delaunay triangulation and so is computable in O(n log n) — the same bound needed just to find the single closest pair.
**Related problems**: Kd-trees (Ch. 12), [[#17.4 Voronoi Diagrams|Voronoi Diagrams]], [[#17.6 Range Search|Range Search]].
**Implementation pointers**: ANN ("the first code I would turn to" — exact & approximate, high-D, up to hundreds of thousands of points); Samet's spatial-index demos / KDTREE2; Ranger (visualization + experimentation tool); Nearpt3 (specialized for huge 3D point sets).

### 17.6 Range Search
**Definition**: Find all points of a set lying within a query region.
**Input/Output**: Set S of n points in E^d, query region Q → the points of S lying within Q.
**Key facts / practical notes**
- Core applications: database/GIS queries (e.g., "all people with income $0–10k and height 6'0"–7'0""), defining orthogonal (axis-parallel box) range queries as the easiest case.
- Few queries → brute-force per-point test is fine; nonconvex query regions should be decomposed into convex pieces/triangles first (fast inside-test for convex shapes).
- General multi-dimensional solution: kd-tree depth-first traversal, pruning subtrees whose bounding rectangle misses the query region — the practical default, essential in higher dimensions.
- Dynamic point sets favor a Delaunay-triangulation-based approach: point-locate into the region, then DFS outward from a nearby vertex, pruning once points are too far to matter; edge-flip keeps the triangulation current after insert/delete.
- Counting-only queries (not identification) can be answered in O(lg n) via precomputed dominance counts (DOM(p) = points dominated by p) over an O(n²)-space grid — trades space for query speed; kd-tree adaptations give a more space-efficient version.
- Nonorthogonal (non-rectangle) query regions are considerably harder — worst-case bounds exist for half-plane queries (O(lg n)), but simplex queries have proven lower bounds precluding efficient worst-case structures.
**Related problems**: Kd-trees (Ch. 12), [[#17.7 Point Location|Point Location]].
**Implementation pointers**: CGAL and LEDA (dynamic Delaunay-based + range-tree structures, O(k + lg²n) orthogonal queries); ANN (approximate circular/orthogonal via fixed-radius nearest-neighbor queries); Ranger (up to 25 dimensions, various Minkowski metrics).

### 17.7 Point Location
**Definition**: Determine which region of a planar subdivision contains a query point.
**Input/Output**: A decomposition of the plane into polygonal regions, query point q → the region containing q.
**Key facts / practical notes**
- Canonical application: police/emergency dispatch mapping a crime-scene point to its containing precinct.
- Simplest case — inside/outside a single polygon P: cast a ray from q, count boundary crossings; odd = inside (the "crossing number" / ray-casting test), O(n) per query, O(lg n) for convex polygons via binary search.
- Repeated queries on the same subdivision justify building a search structure rather than re-testing per query: triangulate regions first (fast inside-triangle test), then overlay either a regular k×k grid file (works well if regions are fairly uniform) or a kd-tree hierarchy (the default above 2D, and for irregular 2D subdivisions).
- "Walking" is a simple, broadly applicable technique: start near q, repeatedly cross into the neighboring cell via ray-shooting until the target cell is reached — expected O(n^(1/d)) steps for regular arrangements (linear worst case).
- Worst-case-optimal O(lg n) is achievable via the **slab method** (horizontal lines through every vertex, two nested binary searches) at O(n²) space, or Kirkpatrick's triangulation-refinement hierarchy at linear space and O(lg n) height — the right tool when guarantees matter, but kd-trees/walking suffice for most real applications.
**Related problems**: Kd-trees (Ch. 12), [[#17.4 Voronoi Diagrams|Voronoi Diagrams]], [[#17.5 Nearest Neighbor Search|Nearest Neighbor Search]].
**Implementation pointers**: CGAL (jump-and-walk + worst-case logarithmic) and LEDA (partially persistent search trees); ANN (locate a nearby cell boundary to start walking); Arrange (randomized incremental, point location on arrangements); O'Rourke's point-in-polygon routines.

### 17.8 Intersection Detection
**Definition**: Determine which pairs of a set of segments/polygons intersect, or compute the intersection itself.
**Input/Output**: A set of lines/segments l1,...,ln, or a pair of polygons/polyhedra P1, P2 → intersecting pairs, or the intersection region of P1 and P2.
**Key facts / practical notes**
- Applications: virtual-reality collision detection (don't let the avatar walk through walls), VLSI design-rule checking (detect shorting crossed traces before fabrication).
- Detection (does an intersection exist) is often easier and sufficient compared to computing the exact intersection geometry.
- Any two non-parallel lines intersect in exactly one point (O(n²) brute force over all pairs); segments are harder since many may not intersect at all — output-sensitive algorithms taking O(n lg n + k) time (k = number of intersections) via a **planar sweepline** are the right tool when intersections are expected to be rare (e.g., VLSI checking).
- Convex-convex polygon intersection is easy and well-behaved: O(n+m) via sweepline, and the result is itself convex with ≤n+m vertices; nonconvex-nonconvex intersections can be disconnected and quadratic in size — much uglier.
- Repeated queries on a static scene (e.g., walkthrough with one moving avatar) benefit from bounding-box pre-filtering: cheap box-box tests first, full geometric test only when boxes overlap.
- The sweepline algorithm's core machinery — an event queue (future: insertions/deletions/intersections ordered by x) and a horizon (present: segments crossing the current sweep position, in a balanced-tree dictionary) — is the generic template reused across many geometry problems in this chapter.
**Related problems**: [[#17.15 Maintaining Line Arrangements|Maintaining Line Arrangements]], [[#17.14 Motion Planning|Motion Planning]].
**Implementation pointers**: CGAL and LEDA (Bentley-Ottmann sweepline, O((n+k) lg n)); O'Rourke's convex-polygon intersection code; UNC GAMMA's SWIFT++ (collision detection, distances, contacts); Qhull (half-space intersection via convex hull duality).

### 17.9 Bin Packing
**Definition**: Pack items into the fewest possible fixed-capacity bins.
**Input/Output**: n items with sizes d1,...,dn, m bins with capacities c1,...,cm → an assignment using the smallest number of bins.
**Key facts / practical notes**
- Applications: cutting stock (laying out parts on sheet metal/cloth to minimize waste), shipping/logistics (fitting boxes into the fewest trucks).
- NP-complete even in the simplest 1D case (a special case of knapsack / integer partition) — heuristics, not exact algorithms, are the practical path.
- **First-fit decreasing** (sort items largest-first, insert each into the first bin with room, open a new bin only if none fits) is the recommended default: provably uses at most 22% more bins than optimal in 1D, usually much better in practice, and implementable in O(n lg n + bn) (or O(n lg n) with a binary-tree bin-space tracker).
- On-line (items arrive one at a time) is strictly harder than off-line (full item set known upfront, allowing sort-first strategies).
- Practical constraints are easy to fold into the insertion order: place fixed-orientation items early, "do-not-stack" items late.
- Geometric (non-box) parts are typically handled by first enclosing each part in its own minimum-area/volume bounding box, then applying standard box bin-packing — simpler than packing arbitrary shapes directly, at some cost in wasted space from the enclosing boxes.
**Related problems**: Knapsack problem (Ch. 13), set packing (Ch. 18).
**Implementation pointers**: Martello & Toth's Fortran knapsack codes; David Pisinger's C codes for knapsack/bin-packing/container-loading variants; near-linear-time minimum-bounding-box approximation code (for geometric parts).

### 17.10 Medial-Axis Transform
**Definition**: Find the "skeleton" of a shape — points with more than one closest boundary point.
**Input/Output**: A polygon or polyhedron P → the set of interior points with ≥2 closest points on ∂P.
**Key facts / practical notes**
- Purpose: thin a shape to its essential structure ("skeleton") robust to stroke-width/font changes — used in OCR and computer vision via skeleton-to-skeleton edit-distance comparison.
- The medial-axis transform of a simple polygon is always a tree (a polygon with holes gives a planar graph instead), which is why skeleton comparison is tractable via dynamic programming / tree-edit-distance.
- Directly derivable from the **line-segment Voronoi diagram**: the medial axis of polygon P is exactly the portion of the Voronoi diagram of P's boundary segments that lies inside P.
- The related **straight skeleton** uses bisectors equidistant to supporting lines (not edges) rather than true distance — identical to the medial axis for convex polygons, easier to compute in general, and composed purely of polygonal (not curved) edges.
- Pixel/image-based computation uses a direct "brush fire" thinning simulation (fire races inward from all boundary pixels; skeleton = where fires meet) — simple to implement but geometrically imprecise (skeleton may not be a tree, points only approximately equidistant).
**Related problems**: [[#17.4 Voronoi Diagrams|Voronoi Diagrams]], [[#17.16 Minkowski Sum|Minkowski Sum]].
**Implementation pointers**: CGAL (straight-skeleton package + offset-contour routines); VRONI (robust line-segment/point/arc Voronoi diagrams, tested to millions of vertices); Cocone and Powercrust (medial-axis-based surface reconstruction from point clouds).

### 17.11 Polygon Partitioning
**Definition**: Split a polygon/polyhedron into a small number of simple (usually convex) pieces.
**Input/Output**: A polygon or polyhedron P → a partition into a small number of simple pieces.
**Key facts / practical notes**
- Motivation: many geometric algorithms are far simpler on convex pieces than on one nonconvex shape, making this a standard preprocessing step.
- Triangulation is the most extreme partition (always exactly n−2 triangles for an n-vertex polygon) but is "the mother of all polygon partitioning problems" — it doesn't minimize piece count, only produces the simplest possible pieces.
- Partitioning (non-overlapping) vs. covering (overlap allowed) — partitioning is simpler to do correctly and any covering need can be satisfied by a partition, at the cost of potentially more pieces.
- **Hertel-Mehlhorn heuristic**: triangulate, then greedily delete any chord that doesn't create a reflex (>180°) angle — simple, efficient, and guarantees no more than 4× the optimal minimum convex piece count. Recommended default unless minimizing pieces is critical.
- Exact minimum-piece decomposition is solvable by dynamic programming: O(n⁴) naive, O(n + r²min(r²,n)) with better data structures (r = number of reflex vertices); allowing Steiner points can reduce pieces further at the cost of a more complex O(n³) algorithm.
- Related: art gallery problems (minimum guards to see every interior point) — a polygon-covering problem using star-shaped pieces.
**Related problems**: [[#17.3 Triangulation|Triangulation]], set cover (Ch. 18).
**Implementation pointers**: CGAL's polygon-partitioning library (Hertel-Mehlhorn, optimal O(n⁴) DP, and O(n lg n) monotone-partition sweepline); GEOMPACK (Fortran 77, 2D/3D triangulation and convex decomposition).

### 17.12 Simplifying Polygons
**Definition**: Reduce a polygon/polyhedron to fewer vertices while keeping its shape close to the original.
**Input/Output**: Polygon/polyhedron p with n vertices → p′ with n′ < n vertices resembling p as closely as possible.
**Key facts / practical notes**
- Two main uses: denoising a scanned/noisy shape, and data compression for faster graphics rendering of complex models.
- Convex hull is the simplest possible simplification but destroys concavities that may carry the interesting signal (an OCR system using hulls would confuse 'X' and 'I', since both hulls are boxes).
- Vertex-deletion-only heuristics ("drop vertices forming a tiny triangle or huge angle") degrade shape quickly; the standard, more robust approach is the **Douglas-Peucker algorithm**: start from two vertices, repeatedly insert whichever remaining vertex deviates most from the current simplified boundary, in O(kn) for k inserted points.
- Guaranteeing a simple (non-self-intersecting) simplified polygon needs extra care — local heuristics don't guarantee this; the **minimum-link path** approach (fatten the boundary by an error tolerance ε, find the simplest cycle within this channel) does guarantee staying within ε of the original and produces a simple polygon.
- 3D simplification is considerably harder — finding the minimum-vertex convex polyhedron between two nested convex polyhedra is NP-complete, though approximations exist.
**Related problems**: Fast Fourier transform (Ch. 13), [[#17.2 Convex Hull|Convex Hull]].
**Implementation pointers**: Snoeyink's Douglas-Peucker implementation (efficient worst-case); Simplification Envelopes (level-of-detail generation, preserves holes, prevents self-intersection); QSlim (quadric-based, fast, high-quality); Cocone/Powercrust (medial-axis-based simplification).

### 17.13 Shape Similarity
**Definition**: Measure how similar two polygonal shapes are.
**Input/Output**: Two polygonal shapes P1, P2 → a similarity/distance measure.
**Key facts / practical notes**
- Canonical application: optical character recognition — matching an unknown scanned shape against a library of letter models. Explicitly flagged as "inherently ill-defined" since "similar" is application-dependent — expect significant tuning regardless of method chosen.
- **Hamming distance**: area of symmetric difference after overlay (reduces to polygon intersection/union + area computation); simple and fast on bitmaps, but the hard part is finding the correct alignment first, and it captures only a crude notion of shape.
- **Hausdorff distance**: the maximum distance from any point on P1 to its nearest point on P2 — asymmetric (a thin protrusion on P1 can blow up the distance even if P2 is otherwise well-covered); more robust to uniform boundary noise than Hamming distance.
- **Skeleton comparison**: thin both shapes (§17.10) to tree skeletons, then compare via a subgraph-isomorphism-like match on topology and edge length/slope — a more structural, less alignment-sensitive approach.
- **Support vector machines** / learned classifiers: extract simple features (area, sides, holes) and let a trained classifier decide similarity — powerful with enough data but opaque; the book's cautionary anecdote is a classic (a military car-vs-tank classifier that had actually learned to detect cloudy skies in the background).
**Related problems**: [[#16.9 Graph Isomorphism|Graph Isomorphism]] (Ch. 16), [[#17.10 Medial-Axis Transform|Medial-Axis Transform]].
**Implementation pointers**: Hausdorff-based image comparison (C); turning-function metric implementation (Ressler); SVM libraries — LIBSVM (widely used), SVMlight, kernel-machine library.

### 17.14 Motion Planning
**Definition**: Find a collision-free path for a shape moving among obstacles.
**Input/Output**: A polygonal robot starting at position s in a room of polygonal obstacles, goal t → the shortest collision-free route from s to t.
**Key facts / practical notes**
- Applications beyond robotics: molecular docking (can a drug molecule reach a binding site?), computer animation (interpolate intermediate frames between two scenes).
- Point robot ("geometric shortest path"): build the **visibility graph** (obstacle vertices connected if mutually visible), weight edges by distance, run Dijkstra — the most readily implementable approach.
- Polygonal (non-point) robot adds degrees of freedom (translation, rotation, articulated joints), each adding a dimension to the configuration space — more freedom usually means a path is more likely to exist but harder to find.
- Simplification tricks: bound the robot in a disk (removes rotation from consideration, since a disk is orientation-invariant, reducing to pure translation); for translation-only motion, the **expanded-obstacles approach** (Minkowski-sum each obstacle with the robot shape — see §17.16) reduces polygonal-robot planning back to the solved point-robot case.
- Unknown-map settings: either build a map while exploring, or use the simple-but-incomplete "sightless man with a compass" heuristic (walk toward the goal, trace around obstacles when blocked) — fails in sufficiently complex environments.
- The dominant practical technique is **probabilistic roadmap** construction: randomly sample legal configuration-space points, connect pairs with a clear direct path, then run shortest-path search over this sampled graph — scales to many degrees of freedom where exact free-space methods (the "piano mover's problem," solvable in O(n^d lg n) for d degrees of freedom per Canny) become impractical.
**Related problems**: Shortest path (Ch. 15), [[#17.16 Minkowski Sum|Minkowski Sum]].
**Implementation pointers**: Motion Planning Toolkit / SBL (C++, probabilistic roadmap planner); UNC GAMMA's SWIFT++ (collision detection); CGAL (visibility graphs, Minkowski sums); O'Rourke's toy two-jointed-arm planner.

### 17.15 Maintaining Line Arrangements
**Definition**: Construct and query the decomposition of the plane induced by a set of lines.
**Input/Output**: A set of lines/segments l1,...,ln → the arrangement (planar decomposition) they define.
**Key facts / practical notes**
- Reframing tool for otherwise-awkward problems: degeneracy testing (do any 3 of n lines meet at a point? — build the arrangement, check vertex degrees, O(n²) instead of brute-force O(n³)); satisfying the maximum number of linear constraints (every point within one cell satisfies the same constraint set, so testing one point per cell suffices).
- Construction is incremental: insert lines one at a time, walking across and splitting affected cells. The **zone theorem** guarantees the kth inserted line crosses only O(k) cells with O(k) total boundary edges — this bounds total construction time to O(n²) overall.
- **Duality transformation** (line y=2ax−b ↔ point (a,b)) lets point problems be solved as line-arrangement problems and vice versa — e.g., "do any 3 of n points lie on a line?" becomes exactly the degeneracy-testing problem above with roles swapped.
- Despite their conceptual power, arrangements are "not as popular in practice as might be supposed," per Skiena, because they require real understanding to apply correctly — CGAL's robust arrangement package is cited as finally making the investment worthwhile.
- Generalizes to higher dimensions (hyperplane arrangements) with the zone theorem scaling to O(n^d) total complexity — directly relevant to the free-space complexity underlying exact motion planning (§17.14).
**Related problems**: [[#17.8 Intersection Detection|Intersection Detection]], [[#17.7 Point Location|Point Location]].
**Implementation pointers**: CGAL's arrangements-of-curves package ("the starting point for any serious project using arrangements"); topological-sweep C++ code (Tufts); Arrange (C, randomized incremental construction + point location).

### 17.16 Minkowski Sum
**Definition**: Compute the vector-sum (convolution) of two point sets or polygons.
**Input/Output**: Point sets or polygons A, B with n, m vertices → A+B = {x+y | x∈A, y∈B}.
**Key facts / practical notes**
- Core uses: motion planning (fatten obstacles by the robot's shape via Minkowski sum, reducing polygonal-robot planning to point-robot planning — see §17.14), shape simplification (fatten a boundary to build a channel for a minimum-link simplification), and general shape smoothing (convolving with a small disk removes minor nicks).
- Rasterized/pixel inputs have a simple direct algorithm (sum every coordinate pair, darken the resulting pixel); explicit polygonal Minkowski sums are more involved.
- **Offsetting** (expand a shape by a fixed tolerance t) is just the Minkowski sum with a disk of radius t — the result's boundary mixes circular arcs and straight segments, not a pure polygon.
- Convexity drives difficulty sharply: convex+convex sum is O(n+m) and stays convex (slide one polygon along the other's boundary); convex+nonconvex can reach size Θ(nm); nonconvex+nonconvex can reach size Θ(n²m²) with surprising holes created or destroyed — described as "ugly in a majestic sort of way."
- Practical approach for the general case: triangulate both polygons, compute the (easy) Minkowski sum of every triangle pair, then union all O(nm) resulting convex pieces via plane sweep (§17.8); partitioning into a few convex pieces first (§17.11) is usually far more efficient than full triangulation.
**Related problems**: [[#17.14 Motion Planning|Motion Planning]], [[#17.10 Medial-Axis Transform|Medial-Axis Transform]].
**Implementation pointers**: CGAL's Minkowski sum package (robust, exact and approximate offsets); Fogel & Halperin's 3D convex-polyhedra Minkowski sum code.

## Cross-reference map

```mermaid
graph LR
    RP["17.1 Robust Primitives"] --> CH["17.2 Convex Hull"]
    RP --> ID["17.8 Intersection Detection"]
    CH --> TR["17.3 Triangulation"]
    CH --> VD["17.4 Voronoi Diagrams"]
    TR <--> VD
    VD --> NN["17.5 Nearest Neighbor Search"]
    VD --> MAT["17.10 Medial-Axis Transform"]
    NN --> RS["17.6 Range Search"]
    RS --> PL["17.7 Point Location"]
    VD --> PL
    ID --> LA["17.15 Maintaining Line Arrangements"]
    PL --> LA
    TR --> PP["17.11 Polygon Partitioning"]
    PP --> SP["17.12 Simplifying Polygons"]
    MAT --> SP
    MAT --> SS["17.13 Shape Similarity"]
    SS -.->|"structural comparison"| GI["Ch16: Graph Isomorphism"]
    ID --> MP["17.14 Motion Planning"]
    MS["17.16 Minkowski Sum"] --> MP
    MAT --> MS
    BP["17.9 Bin Packing"] -.->|"shares NP-complete roots"| KS["Ch13: Knapsack"]
```

The chapter builds in clear layers: §17.1 (robust primitives) underpins everything; §17.2–17.4 (hull, triangulation, Voronoi) are the foundational structures that §17.5–17.7 (nearest neighbor, range search, point location) query against; §17.8 and §17.15 (intersection, arrangements) share the sweepline/duality toolkit; §17.9–17.13 (packing, skeletons, partitioning, simplification, similarity) are shape-manipulation problems that often consume the earlier structures as subroutines; §17.14 and §17.16 (motion planning, Minkowski sum) are the applied capstone, directly reusing intersection detection and the medial axis/skeleton machinery.

## Claude's pick

1. **17.2 Convex Hull** — the single most reusable primitive in this chapter; nearly every other entry either builds on it directly or shares its core algorithmic idea (Graham scan's sort-and-sweep pattern recurs everywhere).
2. **17.5 Nearest Neighbor Search** — comes up constantly outside pure geometry (recommendation systems, classification, spatial indexing); the book's practical guidance on kd-trees vs. approximate methods above ~20 dimensions is immediately actionable.
3. **17.9 Bin Packing** — unlike most of this chapter, it's not really "geometric" at all, but the first-fit-decreasing heuristic with its clean 22% worst-case bound is one of the few entries here with a simple, provably-good, trivially-implementable answer that working engineers hit constantly (scheduling, logistics, resource allocation).

## Related
[[The Algorithm Design Manual - MOC]]
[[Chapter 16 - Catalog - Graph Problems Hard]]
