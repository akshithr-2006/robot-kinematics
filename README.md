# Robot-Kinematics

# Week 1 Notes — Maths & Vectors

# DAY - 1

## 1. Notes (in my own words)

1. **What a vector is:** A vector is an arrow with a magnitude (length) and a direction. In coordinates, `(2, 1)` means moving 2 units right and 1 unit up from the origin.
2. **Adding vectors:** Geometrically, you place the tail of the second vector at the tip of the first (tip-to-tail), and the sum goes from the first tail to the last tip. Algebraically, you add matching components: `(2, 1) + (1, 3) = (3, 4)`.
3. **Scaling vectors:** Multiplying by a scalar stretches or shrinks the arrow while keeping it on the same line—for example, `3 × (2, 1) = (6, 3)`. A negative scalar reverses the direction (flips it 180°).
4. **Why vectors matter for robots:** Position (where a joint or end-effector is), velocity (how fast and in which direction it moves), and force/torque (pushes and twists acting on links) are all vectors. Kinematics and control rely on combining and scaling them cleanly.

## 2. Hand-Drawn Vector Check

Given:
- $\mathbf{a} = (3, 1)$
- $\mathbf{b} = (1, 2)$
- $\mathbf{c} = (-2, 2)$

### Calculations

| Expression | Component-wise calculation | Result |
| --- | --- | --- |
| $\mathbf{a} + \mathbf{b}$ | $(3 + 1,\; 1 + 2)$ | `(4, 3)` |
| $\mathbf{a} + \mathbf{b} + \mathbf{c}$ | $(4 + (-2),\; 3 + 2)$ | `(2, 5)` |
| $2\mathbf{a} - \mathbf{b}$ | $(2(3) - 1,\; 2(1) - 2) = (6 - 1,\; 2 - 2)$ | `(5, 0)` |

### Tip-to-tail graph paper check

- **$\mathbf{a} + \mathbf{b}$:** Start at $(0, 0)$, draw $\mathbf{a}$ to $(3, 1)$, then draw $\mathbf{b}$ from $(3, 1)$ to $(4, 3)$.
- **$\mathbf{a} + \mathbf{b} + \mathbf{c}$:** Continue from $(4, 3)$ by drawing $\mathbf{c} = (-2, 2)$ to land at $(2, 5)$.
- **$2\mathbf{a} - \mathbf{b}$:** Draw $2\mathbf{a} = (6, 2)$ from $(0, 0)$, then add $-\mathbf{b} = (-1, -2)$ from $(6, 2)$ to land at $(5, 0)$.

# DAY - 2
![Week 1 Handwritten Notes](assets/week1(DAY-2)-handwritten-notes.png)