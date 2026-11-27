**Binary Search Midpoint Overflow**

* **Problem:** `(low + high) // 2` can exceed the 32-bit integer limit ($2^{31} - 1$) in C++ or Java when `low` and `high` are large.
* **Fix:** `mid = low + (high - low) // 2` — subtracts first, so the intermediate value never exceeds `high`.
* **Python:** Doesn't overflow (arbitrary-precision ints), but using the subtraction form is a good cross-language habit.
