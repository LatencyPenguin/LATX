# Latency Penguin AI – Architecture

This document gives a deeper look into how the components inside the repo fit together.

The core idea is to keep **read latency** low while still doing non-trivial analysis.
That is why the system prefers:

- cached, pre-aggregated inputs
- simple, interpretable models
- aggressive time-based decay

See the inline diagrams in the README for a high-level overview.
