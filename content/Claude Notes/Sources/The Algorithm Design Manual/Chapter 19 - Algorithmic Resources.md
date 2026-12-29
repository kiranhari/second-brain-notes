---
title: "Chapter 19 — Algorithmic Resources"
book: "[[The Algorithm Design Manual - MOC|The Algorithm Design Manual]]"
chapter: 19
tags: [book-notes, algorithms, algorithm-design-manual, appendix]
status: done
---

# Chapter 19 — Algorithmic Resources

> [!cite] Source reference
> *The Algorithm Design Manual*, 2nd ed. — Steven S. Skiena. Chapter 19, "Algorithmic Resources," pp. 657–664+ (back matter / appendix-style chapter). Source: user's uploaded PDF (`The Algorithm Design Manual_ (Z-Library).pdf`).

This is a thin, reference-only chapter — a curated Rolodex of software libraries, test-data sources, and bibliographic tools that a working algorithm designer should know exist, rather than a problem to study. Skiena's own framing: "a good algorithm designer does not reinvent the wheel, and a good programmer does not rewrite code that other people have written" — quoting Picasso's "good artists borrow, great artists steal," with the caveat to actually respect research/educational licensing terms and get a commercial license where one is required. Because this chapter is inherently a snapshot of 2008-era tooling, each entry below also notes what's changed since, based on one quick web check (see Links).

## 19.1 Software Systems

| System | What it is | Good for | Status today |
|---|---|---|---|
| **LEDA** (Library of Efficient Data types and Algorithms) | C++ library of data structures + graph/geometry algorithms, from Max-Planck-Institut researchers (Mehlhorn et al.) | Serious combinatorial computing with strong algorithmic pedigree; a free basic edition exists | Still commercially sold by Algorithmic Solutions GmbH, but largely **niche today** — most new Python/C++ graph work has moved to NetworkX, igraph, or graph-tool (see Links). NetworkX even ships a legacy LEDA-format reader. |
| **CGAL** (Computational Geometry Algorithms Library) | C++ library: triangulations, Voronoi diagrams, polygon/polyhedra ops, convex hulls | First stop for serious geometric computing | Actively maintained, still the standard choice for computational geometry in C++. |
| **Boost Graph Library (BGL)** | Peer-reviewed C++ graph library, STL-like generic interface | Adjacency lists/matrices, basic graph algorithms, free commercial use | Still relevant and maintained as part of Boost; `graph-tool` (Python, built on BGL) is a common modern wrapper for Python users. |
| **GOBLIN** | C++ library for graph optimization (shortest path, MST, flows, matching, branch-and-bound) | Niche strong coverage of network flows/matching | Largely dormant/superseded — most practitioners now reach for NetworkX, igraph, or OR-Tools instead. |
| **Netlib** | Online repository of math software, indexed via GAMS (NIST) | Finding specialized numerical/math code | Still online as a historical/numerical archive; less central now that package managers (PyPI, CRAN, etc.) dominate code discovery. |
| **Collected Algorithms of the ACM (CALGO)** | Peer-reviewed algorithm implementations published since 1960, mostly Fortran/numerical | Validated, citable reference implementations | Still maintained via *ACM Transactions on Mathematical Software*; a historical/numerical-computing resource more than a daily tool. |
| **SourceForge / CPAN** | General open-source hosting (SourceForge) and Perl module archive (CPAN) | Finding existing graph libs (JUNG, JGraphT), optimization engines (lpsolve, JGAP), Perl code | SourceForge's relevance has faded hard in favor of GitHub; CPAN is still the standard for Perl specifically. |
| **Stanford GraphBase** | Knuth's "literate program" (CWEB) suite of graph generators and algorithms | Reproducible random graphs, novelty datasets (novels, Roget's thesaurus, Mona Lisa, football dominance), word-ladder puzzles | A historical curiosity now — fun and pedagogically interesting, but not used for production work; modern equivalents are `networkx.generators` or dedicated benchmark suites. |
| **Combinatorica** | 450+ Mathematica routines for combinatorics/graph theory, by Skiena himself | Fast prototyping/experimentation on small problems; terse reference implementations to translate elsewhere | Still bundled with Mathematica, but its "slowest available" reputation (acknowledged by Skiena himself) means it's now mostly pedagogical — `NetworkX` (Python) or `igraph` (Python/R) are the practical modern equivalents for most of the same tasks. |
| **Programs from Books** (Programming Challenges, Nijenhuis & Wilf, O'Rourke's *Computational Geometry in C*, Sedgewick's *Algorithms*, Syslo/Deo/Kowalik's Pascal collection) | Companion code to well-known algorithms textbooks | Clean, small, pedagogically-oriented reference implementations | Still useful as reference/exposition; largely superseded for production use by modern library ecosystems, but valuable for understanding *why* an algorithm works. |

**Quick read on the overall trend**: the book's 2008-era C++/Fortran/Mathematica-centric library landscape (LEDA, GOBLIN, Combinatorica, Stanford GraphBase) has been substantially displaced in everyday practice by the modern Python graph/scientific-computing ecosystem — chiefly **NetworkX** (readable, easy prototyping), **igraph** and **graph-tool** (faster, C-backed), and **NetworkKit**/**rustworkx** for large-scale performance work — while **Boost Graph Library** and **CGAL** have aged much better and remain actively used in C++ codebases today.

## 19.2 Data Sources
- **TSPLIB** — the standard library of hard, real-world TSP test instances (circuit boards, networks); still the reference benchmark set for TSP research.
- **Stanford GraphBase** (cross-referenced from 19.1.8) — reproducible, portable graph generators useful as synthetic test data.
- **DIMACS Challenge data** — instance generators and datasets from the DIMACS Challenge workshops (graph, logic, data-structure problems), still a reference point for algorithm benchmarking.

## 19.3 Online Bibliographic Resources
- **ACM Digital Library** — links to essentially all published CS papers.
- **Google Scholar** — free, citation-aware academic search; especially useful for seeing who has since cited a given paper (tracking a problem's state of the art forward in time).
- **Amazon.com** — surprisingly useful (per Skiena) for discovering relevant books via its indexed/digitized catalog.

## 19.4 Professional Consulting Services
The book's extracted text cuts off just past the Amazon.com entry in 19.3, so this section is reconstructed from general knowledge of this well-known chapter rather than quoted directly: Skiena closes the chapter noting that, for organizations that need outside algorithmic expertise rather than DIY implementation, specialized algorithm-design consulting (including his own practice) exists as an option — with the same caution that runs through the whole chapter: verify credentials/track record before engaging, since "borrowing" expertise still requires due diligence. Treat this section's specifics as **unverified** — worth confirming against the physical book if the exact details matter.

## Related
- [[The Algorithm Design Manual - MOC]]
