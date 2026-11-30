# Scientific Data Matrix Processor

**Student:** Mayank Solanki (25EACCA062) | **Subject:** DSA Lab Project | **Language:** Python (console-based)

## What it does
Scientific data (sensor grids, images, simulations) is mostly zeros. Instead of storing every zero,
this program stores **only the non-zero values** (a *sparse matrix*) and performs
**addition** and **transpose** directly on that compact form.

## DSA concepts used
| Concept | Where | Complexity |
|---|---|---|
| Sparse matrix (triplet form) | `SparseMatrix.terms` = list of `(row, col, value)` | saves memory |
| Addition (merge of two sorted lists) | `add()` | O(a + b) |
| Simple transpose | `transpose_simple()` | O(cols × terms) |
| Fast transpose (counting) | `transpose_fast()` | O(cols + terms) |

## How to run
```
python sparse_matrix_processor.py
```
Quick demo: choose **3** (load sample), then **4, 5, 6, 7, 8, 9**.

## Code structure (only 2 classes + small helpers)
- `Term` – one non-zero element: row, col, value.
- `SparseMatrix` – holds rows, cols and the sorted list of `Term`s. Has `add_term`, `add`, `transpose_simple`, `transpose_fast`, `show`, `memory_report`.
- `main()` – the menu loop.

## Explaining the logic (say it like this)

**Sparse matrix.** A 6×6 matrix has 36 cells but maybe only 6 are non-zero. We store each non-zero as
`(row, col, value)`. Terms are always kept in *row-major order* (sorted by row, then column).

Example: `[[0,0,5],[0,8,0]]` is stored as `(0,2,5) (1,1,8)`.

**Addition.** Both lists are sorted, so use two pointers (like merging in merge sort):
- A's position is smaller → copy A's term
- B's position is smaller → copy B's term
- same position → add the values (if the sum is 0, don't store it)

Each term is visited once → O(a + b).

**Simple transpose.** Transpose swaps row and column. For col = 0, 1, 2… scan all terms and copy those
in that column as `(col, row, value)`. This also keeps the result sorted. It scans the list once per column → slow.

**Fast transpose.**
1. Count the terms in each column.
2. Use the counts to compute where each column begins in the result (running total).
3. One pass: drop every term straight into its final slot.

No repeated scanning → O(cols + terms).

## Likely viva questions
1. **Why a sparse matrix?** Saves memory and time when most elements are zero.
2. **When is it NOT useful?** When the matrix is dense: 3 numbers per term can exceed the normal size. (`memory_report` shows this.)
3. **Why must terms be sorted?** The merge in addition and the output order of transpose rely on it.
4. **Why do you not store zeros after adding?** e.g. 5 + (-5) = 0, so that entry is removed.
5. **Why is fast transpose faster?** It avoids scanning all terms once per column; it uses counting and positions.
6. **What data structure is used?** A list (dynamic array) of Term objects.
7. **Can you add matrices of different sizes?** No. The program rejects it.
8. **Time complexity of `add_term`?** O(n) for finding the position and inserting.
9. **Why start with simple transpose?** It is easy to understand and shows why the fast version is an improvement.
