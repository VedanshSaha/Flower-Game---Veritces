# Interactive Flower Graph — Vertex Coloring Game By **Vedansh Saha**

This project implements an interactive visualization and coloring game on a layered combinatorial structure known as a *flower graph*. The graph is parameterized by two integers: the number of layers `k` and the number of vertices per layer `n`. The application is built using Dash and Dash Cytoscape and is designed to support experimental exploration of graph structure, symmetry, and turn-based coloring dynamics.

---

## Mathematical Structure

The flower graph is constructed as follows:

- Vertices are arranged in `k + 1` concentric layers.
- Each layer contains `n` vertices equally spaced along a circle.
- Vertices within the same layer form a cycle graph \( C_n \).
- Each vertex in layer \( \ell \geq 1 \) connects to two vertices in layer \( \ell - 1 \): one directly aligned and one offset by one index.

This produces a highly symmetric, layered graph with:
- Vertex count:  
  \[
  V = (k + 1)n
  \]
- Edge count:  
  \[
  E = (k + 1)n + 2kn
  \]

Vertices are embedded in the plane using trigonometric parametrization so that rotational symmetry and adjacency relations are visually explicit rather than abstract.

---

## Game Dynamics

The application implements a **turn-based vertex coloring game**:

- Two players alternate turns.
- On each turn, a player selects a vertex, which is then colored either blue or red depending on the current turn.
- The turn alternates deterministically after each move.
- The coloring state is stored implicitly through Cytoscape stylesheet rules rather than modifying the underlying graph.

A reset option clears all colors and restores the graph to its initial neutral state.

---

## Game-Theoretic Interpretation

Although no explicit win condition is enforced, the system naturally models a class of **impartial combinatorial games on graphs**, where:

- The game state is the current partial coloring of vertices.
- Legal moves consist of selecting any uncolored vertex.
- Strategic interest lies in controlling regions of the graph, symmetry breaking, and forcing parity advantages.

The layered structure allows players to reason about influence propagation across layers and to study how local moves affect global structure. The graph’s symmetry makes it suitable for analyzing strategy equivalence under rotation and reflection.

---

## Technical Implementation

- **Python** is used for graph generation and application logic.
- **Dash** provides the reactive web framework.
- **Dash Cytoscape** handles graph rendering and interaction.
- **Dash Bootstrap Components** are used for layout and styling.
- Vertex positions are computed analytically using cosine and sine to preserve geometric regularity.
- Game state is tracked via a `dcc.Store` component controlling turn alternation.

The application is intentionally deterministic aside from user interaction, making it suitable for systematic experimentation.

---

## Purpose

This project was built to explore how abstract combinatorial structures behave when embedded geometrically and subjected to simple game rules. It serves as an experimental platform for studying symmetry, turn-based dynamics, and local-to-global effects in graph-based games.
