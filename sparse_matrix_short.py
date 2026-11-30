class SparseMatrix:
    def __init__(self, rows, cols, terms=None):
        self.rows, self.cols = rows, cols
        self.terms = terms or []

    @staticmethod
    def from_grid(grid):
        terms = [(r, c, v) for r, row in enumerate(grid) for c, v in enumerate(row) if v != 0]
        return SparseMatrix(len(grid), len(grid[0]), terms)

    def add_term(self, r, c, v):
        if not (0 <= r < self.rows and 0 <= c < self.cols):
            print("  ! Position outside the matrix. Ignored.")
            return
        self.terms = sorted([t for t in self.terms if t[:2] != (r, c)] + ([(r, c, v)] if v else []))

    def show(self):
        print(f"\n  Size: {self.rows} x {self.cols}   Non-zero terms: {len(self.terms)}")
        print("  Row  Col  Value")
        for r, c, v in self.terms:
            print(f"  {r:<4} {c:<4} {v}")
        grid = [[0] * self.cols for _ in range(self.rows)]
        for r, c, v in self.terms:
            grid[r][c] = v
        print("\n  Full matrix:")
        for row in grid:
            print("  " + " ".join(f"{v:>6}" for v in row))

    def add(self, other):
        if (self.rows, self.cols) != (other.rows, other.cols):
            print("  ! Both matrices must have the same size.")
            return None
        a, b, res, i, j = self.terms, other.terms, [], 0, 0
        while i < len(a) and j < len(b):
            if a[i][:2] < b[j][:2]:
                res.append(a[i]); i += 1
            elif a[i][:2] > b[j][:2]:
                res.append(b[j]); j += 1
            else:
                total = a[i][2] + b[j][2]
                if total != 0:
                    res.append((a[i][0], a[i][1], total))
                i += 1; j += 1
        return SparseMatrix(self.rows, self.cols, res + a[i:] + b[j:])

    def transpose_simple(self):
        res = [(c, r, v) for col in range(self.cols) for r, c, v in self.terms if c == col]
        return SparseMatrix(self.cols, self.rows, res)

    def transpose_fast(self):
        count = [0] * self.cols
        for _, c, _ in self.terms:
            count[c] += 1
        start = [sum(count[:c]) for c in range(self.cols)]
        res = [None] * len(self.terms)
        for r, c, v in self.terms:
            res[start[c]] = (c, r, v)
            start[c] += 1
        return SparseMatrix(self.cols, self.rows, res)

    def memory_report(self):
        normal, sparse = self.rows * self.cols, 3 * len(self.terms)
        print(f"  Normal matrix stores : {normal} values\n  Sparse (triplet)     : {sparse} values")
        print(f"  Memory saved         : {(normal - sparse) / normal * 100:.1f}%")


def read_num(prompt, integer=True):
    while True:
        try:
            return int(input(prompt)) if integer else float(input(prompt))
        except ValueError:
            print("  ! Invalid number.")


def create_matrix():
    m = SparseMatrix(read_num("  Rows: "), read_num("  Columns: "))
    for k in range(read_num("  Number of non-zero elements: ")):
        print(f"  Element {k + 1}:")
        m.add_term(read_num("    row (from 0): "), read_num("    col (from 0): "), read_num("    value: ", False))
    return m


A = [[0, 0, 5, 0, 0, 0], [0, 8, 0, 0, 0, 0], [0, 0, 0, 0, 3, 0], [0] * 6, [2, 0, 0, 0, 0, 7], [0, 0, 0, 4, 0, 0]]
B = [[0, 0, -5, 0, 0, 1], [0, 2, 0, 0, 0, 0], [0, 0, 0, 6, 0, 0], [0] * 6, [0, 0, 0, 0, 0, 3], [9, 0, 0, 0, 0, 0]]
MENU = """
===== SCIENTIFIC DATA MATRIX PROCESSOR =====
1. Enter matrix A        6. Add A + B
2. Enter matrix B        7. Transpose A (simple)
3. Load sample data      8. Transpose A (fast)
4. Display A             9. Memory saved
5. Display B             0. Exit"""

a = b = None
while True:
    print(MENU)
    ch = input("Enter choice: ").strip()
    if ch == "0":
        break
    if ch == "1": a = create_matrix()
    elif ch == "2": b = create_matrix()
    elif ch == "3": a, b = SparseMatrix.from_grid(A), SparseMatrix.from_grid(B)
    elif ch in "4789" and a is None or ch == "5" and b is None or ch == "6" and (a is None or b is None):
        print("  ! Create the matrices first (option 1/2/3).")
    elif ch == "4": a.show()
    elif ch == "5": b.show()
    elif ch == "6":
        r = a.add(b)
        if r: r.show()
    elif ch == "7": a.transpose_simple().show()
    elif ch == "8": a.transpose_fast().show()
    elif ch == "9": a.memory_report()
    else: print("  ! Invalid choice.")
