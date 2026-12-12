# Shortest arithmetic programs for 1,000 targets (Kaggle, Santa 2026)

Competition: [Santa 2026 - The Elf Calculator](https://www.kaggle.com/competitions/santa-2026), running to 28 January 2027.

## The task

Each puzzle gives a handful of small starting values, a register count and a value limit. You write a straight-line program that builds the puzzle's target numbers using addition, subtraction (only when the result stays positive), multiplication and exact division, with every intermediate result inside the value limit. The score is the total number of steps across all 1,000 scored puzzles, so lower is better and every saved step counts.

The interesting part is that the targets inside one puzzle usually share structure: the same intermediate products and sums appear on the way to several different targets. A solver that treats each target separately wastes steps.

## What I built

A shared-spine planner in plain Python, no libraries beyond the standard library.

- **Value library**: enumerate reachable values up to the puzzle's limit from the starting values, keeping the cheapest way to reach each one (bounded by node and depth budgets).
- **Shared spine search**: search for a set of intermediate values that several targets can be built from, rather than one tree per target. Beam width, level count, a difficulty weighting and a leaf count control the search; three passes are run per puzzle with different settings.
- **Register allocation**: emit the program so that the spine lives in registers and the rest is scheduled around it, including a rematerialisation pass that recomputes cheap values instead of keeping them alive when the register budget is tight.
- **Iteration**: puzzles are ordered by their current best score so effort goes where the gain is, workers run in parallel, and each run only keeps a program if it beats the one already stored. The state is a JSON file of best-known programs per puzzle, so runs compound instead of restarting.

## Result

- **Best public score: 214,014 total steps** (submission `59744195`, 12 December 2026).
- Progression from the first working pipeline on 3 December: 1,490,379 (sample baseline), 656,049, 445,445, then 215,919, 215,135, 214,655, 214,463, 214,328, 214,161, 214,014.

Honest note: the top of the leaderboard is far below this. The last improvements were worth a few hundred steps each, which tells me the search settings are near their limit for this design and the next real gain has to come from a better formulation, not more passes.

## Files

- `santa_main.py` - the planner: puzzle loading and validation, the value library, the solvers (v3, v5, v6), spine planning, register allocation with rematerialisation, and the parallel driver that keeps the best program per puzzle.

Run it as a Kaggle script with `train.csv` from the competition in the working directory. The tuning constants are at the top of the file (`WD_W`, `WD_LV`, `WD_ALPHA`, `NLEAF`, `EVERY`, `PASSES`). `ORDER_JSON` holds the current best score per puzzle, which the driver uses to prioritise.
