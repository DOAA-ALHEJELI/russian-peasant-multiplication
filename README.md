# Russian Peasant Multiplication — Algorithm Design & Analysis

An iterative Python implementation and complexity analysis of the **Russian Peasant Multiplication** algorithm developed for **CSC-1302 (Design and Analysis of Algorithms)** in collaboration with **Lina Alanazi**.

## Overview

The algorithm computes the product of two non-negative integers $n$ and $m$ ($n \ge 0, m \ge 0$) using a **Decrease-and-Conquer (decrease by half)** strategy without using the built-in multiplication operator (`*`). Instead of direct multiplication, it relies on:
- **Halving** $n$ via integer division (`n //= 2`)
- **Doubling** $m$ via self-addition (`m += m`)
- **Conditional addition** (`result += m`) whenever the current value of $n$ is odd (`n % 2 == 1`)

## Algorithm Steps

1. Validate that inputs are non-negative integers; immediately return `0` if either `n == 0` or `m == 0`.
2. Initialize `result = 0`.
3. Loop while `n > 0`:
   - If `n` is odd (`n % 2 == 1`), add the current value of `m` to `result`.
   - Halve `n` (`n //= 2`) and double `m` (`m += m`).
4. Return `result` once `n` reaches `0`.

## Complexity Analysis

- **Worst-Case Time Complexity:** $\Theta(\log n)$ — `n` is halved at every iteration ($\lfloor \log_2 n \rfloor + 1$ steps), with constant-time $\Theta(1)$ operations per step. Maximum additions occur when `n` produces odd values across steps (e.g., `31 -> 15 -> 7 -> 3 -> 1`).
- **Average-Case Time Complexity:** $\Theta(\log n)$ — halving still governs the number of iterations across typical inputs.
- **Best-Case Time Complexity:** $\Theta(1)$ — occurs when `n == 0` or `m == 0` (immediate return) or `n == 1` (single iteration).
- **Space Complexity:** $\Theta(1)$ Auxiliary Space — uses only a fixed set of scalar variables (`result`, `n`, `m`) iteratively, with no extra data structures or recursion stack.

## Test Cases

| Case Type | Inputs `(n, m)` | Expected Output | Notes |
| :--- | :--- | :--- | :--- |
| Standard Case | `(50, 65)` | `3250` | Mix of even and odd steps (`130 + 1040 + 2080`) |
| Power of 2 Case | `(16, 12)` | `192` | Halves down to `1` on the final step, then adds `192` |
| Base Case (`n = 1`) | `(1, 65)` | `65` | Single loop iteration |
| Zero Case | `(0, 65)` | `0` | Immediate boundary return |

## Repository Contents

- `russian_peasant.py` — Clean iterative Python implementation and test runs.
- `Russian_Peasant_Multiplication.pdf` — Project presentation slides.
- `README.md` — Project documentation and complexity summary.
