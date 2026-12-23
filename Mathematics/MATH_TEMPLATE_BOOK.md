# Mathematics Template Book

Use this after attempting a problem from memory. The examples show *why* a
method works; the Python snippets are compact patterns to rewrite, not answers
to memorize character by character.

**Covered work:** All 18 problems from maths sessions 1-9 are completed.
Session 10 is the mixed, unlabelled recall drill at the end of this book.
Use every linked problem as a re-solve, not as an unfinished assignment.

## Recognition map

| Clue in the problem | First idea to test | Problems covered |
| --- | --- | --- |
| GCD, factors, divisibility | Euclid; factorization; multiples | Find GCD of Array, Counting Divisors, Common Divisors |
| Factorial has trailing zeros | Count factors of 5 | Trailing Zeros |
| Repeated moves preserve a property | Derive invariants, then construct | Coin Piles, Two Sets |
| Many prime queries | Sieve once | Count Primes |
| Huge power modulo `m` | Binary exponentiation | Bit Strings, Exponentiation, Count Good Numbers |
| Power in the exponent | Fermat's little theorem, with base conditions | Exponentiation II |
| Subarray sum divisible by `n` | Equal prefix remainders | Subarray Divisibility |
| Choose positions, answer modulo prime | Pascal recurrence or factorial inverses | Pascal's Triangle, Binomial Coefficients |
| Rearrange letters with duplicates | Multinomial coefficient | Creating Strings II |
| Put identical objects into labelled groups | Stars and bars | Distributing Apples |
| Count valid placements more easily via invalid ones | Complement counting | Two Knights |
| Count a union of overlapping divisibility sets | Inclusion-exclusion | Prime Multiples |

For each problem ask: What is being counted or decided? Which equality or
invariant makes it simpler? What input limits rule out a direct loop? What
edge case breaks the neat formula?

All code below uses Python. `MOD = 1_000_000_007` where needed. A math pattern
can be implemented in C++ too; its proof stays the same.

## 1. GCD and Euclid

**Representative problem:** [Find Greatest Common Divisor of Array](https://leetcode.com/problems/find-greatest-common-divisor-of-array/description/).
The question asks for the GCD of the *smallest and largest* elements, not the
GCD of the entire array. For `[6, 9, 15]`, it asks for `gcd(6, 15) = 3`.

**Why Euclid works.** If `a = q*b + r`, then a number divides both `a` and `b`
exactly when it divides both `b` and `r`. Hence `gcd(a,b) = gcd(b,a%b)`.

```text
gcd(48,18)
48 = 2*18 + 12  -> gcd(18,12)
18 = 1*12 +  6  -> gcd(12,6)
12 = 2* 6 +  0  -> answer 6
```

```python
from math import gcd

def find_gcd(nums):
    return gcd(min(nums), max(nums))

# Manual Euclid, if you need to recall it:
def euclid(a, b):
    while b:
        a, b = b, a % b
    return a
```

**Cost:** Euclid `O(log max(a,b))`; min/max scan `O(n)`.
**Watch:** Do not accidentally reduce over every array element for this
particular problem.

## 2. Trailing zeros of a factorial

**Representative problem:** [CSES Trailing Zeros](https://cses.fi/problemset/task/1618/).
Count how many zeros end `n!`. A zero needs one factor `2` and one factor `5`.
There are more `2`s than `5`s in a factorial, so count the `5`s.

```text
25! contains:
  5,10,15,20,25   -> five first factors of 5
  25              -> one extra factor of 5
answer = floor(25/5) + floor(25/25) = 5 + 1 = 6
```

```python
def trailing_zeros(n):
    answer = 0
    while n:
        n //= 5
        answer += n
    return answer
```

**Derivation:** Multiples of `5` each contribute at least one `5`; multiples
of `25` contribute a second; multiples of `125` contribute a third. Therefore
`sum(floor(n/5^k))` for `k >= 1`.
**Cost:** `O(log_5 n)` time, `O(1)` space.
**Watch:** Do not compute `n!`, and do not count only multiples of `5` once.

## 3. Feasibility from move invariants: Coin Piles

**Representative problem:** [CSES Coin Piles](https://cses.fi/problemset/task/1754/).
One move removes `(2,1)` or `(1,2)` from two piles. Can both reach zero?

Let `x` moves remove `(2,1)` and `y` moves remove `(1,2)`:

```text
pile a: 2x + y = a
pile b:  x + 2y = b
------------------
x = (2a-b)/3, y = (2b-a)/3
```

We need nonnegative integers `x,y`. This is equivalent to `a+b` divisible
by `3` and `max(a,b) <= 2*min(a,b)`.

**Why the larger pile cannot exceed twice the smaller one:** Every move
removes one coin from *each* pile, plus one extra coin from one of them. If
the smaller pile starts with `s` coins, we can make at most `s` moves before
it is empty. Even if every one of those moves removes two coins from the
larger pile, we can remove at most `2s` coins from it.

```text
smaller = 3, larger = 7

best possible for emptying the larger pile:
  (7,3) -> (5,2) -> (3,1) -> (1,0)
             -2,-1     -2,-1     -2,-1

The smaller pile is empty, but 1 coin remains in the larger pile.
With (6,3), the same three moves end at (0,0).
```

The equations say the same thing algebraically: `x=(2a-b)/3 >= 0` requires
`b <= 2a`, and `y=(2b-a)/3 >= 0` requires `a <= 2b`. Together these mean
`max(a,b) <= 2*min(a,b)`. The total must **also** be divisible by `3`, since
every move removes exactly three coins.

```text
(a,b) = (4,2): total 6, ratio 2 -> (4,2)->(2,1)->(0,0)
(a,b) = (5,1): total 6, but ratio 5 -> impossible
```

```python
def can_empty(a, b):
    return (a + b) % 3 == 0 and max(a, b) <= 2 * min(a, b)
```

**Cost:** `O(1)`. **Watch:** Divisibility by `3` alone is not sufficient.
The equations prove both necessity and sufficiency: valid integer `x,y`
tell us exactly how many moves of each kind to make.

## 4. Constructive parity: Two Sets

**Representative problem:** [CSES Two Sets](https://cses.fi/problemset/task/1092/).
Split `1..n` into two groups with equal sums. The total is `T=n(n+1)/2`.
If `T` is odd, it cannot be divided equally. If `T` is even, target one group
sum `T/2` and take numbers greedily from largest to smallest.

```text
n = 7: total = 28, target = 14
take 7 -> need 7; take 6 -> need 1; skip 5,4,3,2; take 1
group A = {7,6,1}, group B = {2,3,4,5}
```

Why does this greedy choice work here? At step `x`, if the remaining target is
at most `x`, take that value when you reach it. If the target is larger than
`x`, taking `x` leaves at most `1+...+(x-1)` because the target was originally
at most `1+...+x`. Thus the smaller numbers can finish the sum.

```python
def split_two_sets(n):
    total = n * (n + 1) // 2
    if total % 2:
        return None
    need = total // 2
    first, second = [], []
    for x in range(n, 0, -1):
        if x <= need:
            first.append(x)
            need -= x
        else:
            second.append(x)
    return first, second
```

**Cost:** `O(n)` time and output space. **Watch:** The parity check is about
`T`, not just the parity of `n`.

## 5. Prime sieve and divisor counts

**Representatives:** [Count Primes](https://leetcode.com/problems/count-primes/description/)
and [CSES Counting Divisors](https://cses.fi/problemset/task/1713/).
The first counts primes *strictly below* `n`. The second answers many queries
asking how many positive divisors each number has.

**Sieve idea:** A composite number has a prime factor no larger than its
square root. Once `p` is confirmed prime, cross out `p*p, p*p+p, ...`.

```text
2: cross out 4, 6, 8, ...
3: cross out 9, 12, 15, ...
5: start at 25; smaller multiples were already crossed out
```

```python
def count_primes_below(n):
    if n < 2:
        return 0
    prime = bytearray(b'\x01') * n
    prime[:2] = b'\x00\x00'
    for p in range(2, int((n - 1) ** 0.5) + 1):
        if prime[p]:
            prime[p * p:n:p] = b'\x00' * len(prime[p * p:n:p])
    return sum(prime)
```

**Divisor-count theorem:** If `x = p1^e1 * p2^e2 * ...`, each divisor independently
chooses an exponent `0..ei`; hence `d(x)=(e1+1)(e2+1)...`.

```text
12 = 2^2 * 3^1
choose 2-exponent: 0,1,2  (3 choices)
choose 3-exponent: 0,1    (2 choices)
divisors = 3*2 = 6 -> 1,2,3,4,6,12
```

For many bounded queries, use a divisor sieve: each `d` increments every
multiple of `d`. It is the same multiples traversal seen in prime sieves.

```python
def divisor_counts(max_x):
    count = [0] * (max_x + 1)
    for d in range(1, max_x + 1):
        for multiple in range(d, max_x + 1, d):
            count[multiple] += 1
    return count                    # answer query x with count[x]
```

**Cost:** prime sieve `O(n log log n)` time, `O(n)` space;
divisor sieve `O(M log M)` time, `O(M)` space. For CSES `M` can be `10^6`;
the straightforward Python divisor sieve may be tight under its time limit.
**Watch:** `1` is not prime. `d(1)=1`. For one number, factorization is often
better than precomputing every answer.

## 6. Largest shared divisor

**Representative problem:** [CSES Common Divisors](https://cses.fi/problemset/task/1081/).
Find the largest possible GCD of any pair. Instead of inspecting all pairs,
ask for each candidate divisor `d`: how many input values are multiples of `d`?
The first `d` found while scanning downward with count at least two is the
answer.

```text
values = [6, 10, 15]
d=5 divides 10 and 15 -> candidate 5
d=6 divides only 6
largest shared divisor is 5, from pair (10,15)
```

```python
def largest_pair_gcd(values):
    limit = max(values)
    freq = [0] * (limit + 1)
    for x in values:
        freq[x] += 1
    for d in range(limit, 0, -1):
        hits = 0
        for multiple in range(d, limit + 1, d):
            hits += freq[multiple]
            if hits >= 2:
                return d
```

**Why this works:** If two values both have divisor `d`, their GCD is at
least `d`. The greatest such `d` must equal the maximum pair GCD.
**Cost:** `O(M log M + n)` time, `O(M)` space. **Watch:** Add frequencies, so
two copies of the same value count as two elements. `M` is the maximum value,
not the number of input elements.

## 7. Modular powers: repeated squaring

**Representatives:** [CSES Bit Strings](https://cses.fi/problemset/task/1617/)
and [CSES Exponentiation](https://cses.fi/problemset/task/1095/).
Each bit has two independent choices, so `n`-bit strings number `2^n`.
Huge exponents need **binary exponentiation** (repeated squaring): write the
exponent as a sum of powers of two, prepare those powers of `base`, and
multiply into the answer only when the matching exponent bit is `1`.

```text
Exponent 5 = 101 in binary:

exponent place:      4       2       1
bit:                 1       0       1
available power:   a^4     a^2     a^1
decision:          KEEP    SKIP    KEEP

answer = a^4 * a^1 = a^5
```

**Where do those powers come from?** Start with `base = a`. Squaring it
repeatedly gives `a^2`, then `a^4`, then `a^8`, and so on. The `answer`
starts at `1` and collects only the powers whose bits are set.

### Trace: `3^13 mod 100`

`13 = 1101` in binary, so we need `3^8 * 3^4 * 3^1`. The loop reads the
binary digits **from right to left**: `1, 0, 1, 1`. Each table row starts
with the values *before* that iteration. We reduce after every multiply or
square because only the remainder affects the final answer.

| Iteration | Exponent before | Base before | Bit (`exponent & 1`) | Answer after choice | Base after square | Exponent after `// 2` |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Start | `13` (`1101`) | `3` | - | `1` | - | - |
| 1 | `13` | `3` | `1`: take `3^1` | `1*3 % 100 = 3` | `3*3 % 100 = 9` | `6` |
| 2 | `6` | `9` | `0`: skip `3^2` | `3` | `9*9 % 100 = 81` | `3` |
| 3 | `3` | `81` | `1`: take `3^4` | `3*81 % 100 = 43` | `81*81 % 100 = 61` | `1` |
| 4 | `1` | `61` | `1`: take `3^8` | `43*61 % 100 = 23` | `61*61 % 100 = 21` | `0` |

The exponent is now zero, so the function returns `23`. The final squaring
to `21` is harmless; no next iteration uses it.

**Modular multiplication rule:** `(x*y) mod m` equals
`((x mod m)*(y mod m)) mod m`. Thus reduce after each multiply.

```python
def mod_pow(base, exponent, mod):
    answer = 1
    base %= mod
    while exponent:
        if exponent & 1:
            answer = answer * base % mod
        base = base * base % mod
        exponent //= 2
    return answer

# Bit Strings: mod_pow(2, n, 1_000_000_007)
# Exponentiation: mod_pow(a, b, 1_000_000_007)
```

**What each line does:** `exponent & 1` checks the current rightmost bit.
If it is `1`, multiply the current power into `answer`. Then squaring
`base` prepares the power for the *next* bit, while `exponent //= 2`
discards the bit just processed.

**Invariant:** Before each iteration,
`answer * base^exponent` equals the original power, modulo `mod`.
For an odd exponent, multiplying one `base` into `answer` accounts for the
bit we remove. For an even exponent, no multiplication is needed. In both
cases, squaring `base` and halving the remaining exponent preserve the
product. When the exponent reaches zero, `answer` is the result.
**Cost:** `O(log exponent)` time, `O(1)` space.
**Watch:** `0^0=1` by the CSES convention; the loop handles exponent zero.
Python's `pow(base, exponent, mod)` implements this directly.

## 8. Prefix sums and equal remainders

**Representative problem:** [CSES Subarray Divisibility](https://cses.fi/problemset/task/1662/).
Count subarrays whose sum is divisible by `n`, where `n` is array length.
Let `P[k]` be the sum of the first `k` elements. Subarray `[i,j)` has sum
`P[j]-P[i]`. It is divisible by `n` exactly when `P[j]%n == P[i]%n`.

```text
array = [2, 3, 1], n=3
prefix index:      0  1  2  3
prefix sum:        0  2  5  6
remainder mod 3:   0  2  2  0
equal 2s -> subarray [3]   (P[2]-P[1])
equal 0s -> subarray [2,3,1] (P[3]-P[0])
```

```python
def count_divisible_subarrays(arr):
    n = len(arr)
    seen = [0] * n
    seen[0] = 1                # empty prefix
    remainder = answer = 0
    for x in arr:
        remainder = (remainder + x) % n
        answer += seen[remainder]
        seen[remainder] += 1
    return answer
```

**Invariant:** Before counting the current prefix, `seen[r]` counts earlier
prefixes with remainder `r`. Each is one valid subarray ending here.
**Cost:** `O(n)` time and space. **Watch:** Initialize `seen[0]=1` to include
subarrays beginning at index zero. Python `%` yields nonnegative remainders
for positive `n`; in C++ normalize negative values with `(r+n)%n`.

## 9. Counting choices by position

**Representative problem:** [Count Good Numbers](https://leetcode.com/problems/count-good-numbers/description/).
At zero-based even indices, allowed digits are `0,2,4,6,8` (5 choices);
at odd indices, `2,3,5,7` (4 choices). This is a digit string, so a leading
zero is allowed.

```text
length 5:
position:  0 1 2 3 4
choices:   5 4 5 4 5
product:   5^3 * 4^2
```

**Multiplication principle:** Independent choices multiply. There are
`ceil(n/2)` even positions and `floor(n/2)` odd positions.

```python
def count_good_numbers(n):
    mod = 1_000_000_007
    return pow(5, (n + 1) // 2, mod) * pow(4, n // 2, mod) % mod
```

**Cost:** `O(log n)` time. **Watch:** Index parity starts at position `0`,
and `0` itself counts as an even digit.

## 10. Powers of powers: Fermat's little theorem

**Representative problem:** [CSES Exponentiation II](https://cses.fi/problemset/task/1712/).
Compute `a^(b^c) mod P` for the prime `P=1_000_000_007`. The inner exponent
`E=b^c` can be enormous. We need its effect on powers of `a`, without ever
constructing `E`.

### The exponent cycle

**Fermat's little theorem:** If `P` is prime and `a%P != 0`, then
`a^(P-1) = 1 (mod P)`. Multiplying by `a^(P-1)` therefore changes nothing
modulo `P`. Exponents can be reduced modulo `P-1`.

Use a small prime, `P=7`, to see the cycle for `a=3`:

```text
exponent:      0  1  2  3  4  5  6  7  8 ...
3^exponent % 7:1  3  2  6  4  5  1  3  2 ...
               |<----- 6 steps ----->|

After exponent 6 (= P-1), the remainders repeat.
For E=8: 8 % 6 = 2, so 3^8 % 7 = 3^2 % 7 = 2.
```

The general algebra shows why complete cycles can be discarded:

```text
E = q*(P-1) + r          where r = E % (P-1)
a^E = (a^(P-1))^q * a^r
           1^q       * a^r  = a^r  (mod P)
```

`P-1` is a valid period; for some bases the smallest period may be shorter.
We calculate `r = (b^c) % (P-1)` with **binary exponentiation**:
`pow(b, c, P-1)`. This computes only the remainder. The modulus `P-1`
does not need to be prime for that computation.

### The zero-base trap

The cycle argument assumes `a%P != 0`. If `a` is divisible by `P`, a
*positive* exponent gives `0`, even when the reduced exponent is `0`.

```text
Small example: P=7, a=7, b=6, c=1.
Actual E = b^c = 6:      7^6 % 7 = 0
Reduced E = 6 % (7-1)=0: 7^0 % 7 = 1   <- wrong answer
```

First ask whether the **actual** exponent `E=b^c` is zero. With CSES's
convention `0^0=1`, that happens exactly when `b=0` and `c>0`.

```text
                         Is E actually zero?
                        /                   \
                     yes                     no
                      |                       |
                return 1               Is a % P zero?
                                       /           \
                                    yes             no
                                     |               |
                                 return 0      Reduce E modulo P-1;
                                               compute a^reduced % P
```

For example, `a=0, b=0, c=2` means `E=0^2=0`, so the answer is `0^0=1`
under the problem's convention. But `a=0, b=0, c=0` means `E=0^0=1`, so
the answer is `0^1=0`.

```python
def power_tower(a, b, c):
    p = 1_000_000_007

    # The actual exponent b^c is zero only for b=0, c>0.
    if b == 0 and c > 0:
        return 1
    if a % p == 0:
        return 0

    # First power: find b^c modulo the exponent period.
    reduced_exponent = pow(b, c, p - 1)
    # Second power: use that reduced exponent on a.
    return pow(a, reduced_exponent, p)
```

**Cost:** `O(log c + log P)` modular multiplication steps, `O(1)` extra
state in the template. **Watch:** Reduce the *exponent* modulo `P-1` only
after establishing that `a%P != 0`. The two `pow` calls have different
moduli for different reasons: `P-1` comes from Fermat's theorem, while `P`
is the modulus of the requested answer.

## 11. Pascal's triangle and combinations

**Representatives:** [Pascal's Triangle](https://leetcode.com/problems/pascals-triangle/description/)
and [CSES Binomial Coefficients](https://cses.fi/problemset/task/1079/).
`C(n,k)` means the number of **unordered** ways to choose `k` objects from
`n` distinct objects. For example, choosing two from `{A,B,C}` gives
`{A,B}`, `{A,C}`, `{B,C}`, so `C(3,2)=3`.

### Small inputs: build Pascal's triangle

Pick one particular object, say `A`. Every choice belongs to exactly one
of two groups:

```text
Choose k from n objects
       |
       +-- Include A: choose k-1 more from the other n-1 -> C(n-1,k-1)
       |
       +-- Exclude A: choose all k from the other n-1   -> C(n-1,k)

C(n,k) = C(n-1,k-1) + C(n-1,k)
```

The two groups cannot overlap, and together they contain every possible
choice. Starting with `C(0,0)=1`, this gives the triangle:

```text
row 0:          1
row 1:         1 1
row 2:        1 2 1
row 3:       1 3 3 1
row 4:      1 4 6 4 1
                   ^
                 3 + 3

Edges stay `1`: choose nothing or choose everything. Each inner entry is
the sum of its two parents, so `C(4,2)=C(3,1)+C(3,2)=3+3=6`.
```

```python
def pascal_triangle(num_rows):
    rows = []
    for n in range(num_rows):
        row = [1] * (n + 1)
        for k in range(1, n):
            row[k] = rows[-1][k - 1] + rows[-1][k]
        rows.append(row)
    return rows
```

**Cost:** `O(r^2)` time and output space for `r` rows. This is useful when
the triangle itself is requested or `n` is small. CSES asks up to `10^5`
queries with `n` as large as `10^6`, so building a triangle up to that row
is too expensive.

### Many large queries: factorials and modular inverses

Counting ordered choices gives `n!/(n-k)!`. Every chosen group has `k!`
internal orders, so divide by `k!` as well:

```text
C(n,k) = n! / (k! * (n-k)!)
```

Under a modulus, ordinary `/` cannot be used. A **modular inverse** of `x`
is a number `inv(x)` such that `x * inv(x) % P == 1`. For example, modulo
`7`, the inverse of `3` is `5`, because `3*5=15`, and `15%7=1`.

When `P` is prime and `x%P != 0`, Fermat's theorem gives
`x^(P-1)=1 (mod P)`. Taking one `x` out shows
`x * x^(P-2)=1 (mod P)`, so `inv(x)=x^(P-2) % P`.

```text
C(n,k) mod P
  = fact[n] * inv_fact[k] * inv_fact[n-k] mod P

where fact[i]     = i! mod P
      inv_fact[i] = (i!)^(-1) mod P
```

**Why only one expensive inverse?** Build all factorials forward, invert
the largest factorial once, then derive every smaller inverse factorial
backward:

```text
fact:      0! -> 1! -> 2! -> ... -> M!
                                   |
                     one pow(fact[M], P-2, P)
                                   |
inv_fact:  0!^-1 <- 1!^-1 <- ... <- M!^-1

Because i! = i * (i-1)!:
inv_fact[i-1] = inv_fact[i] * i  (mod P)
```

Here is the backward pass with `P=7` and `M=4`:

```text
fact[0..4] = [1, 1, 2, 6, 3]       (4! = 24 = 3 mod 7)
inv_fact[4] = inverse(3) = 5       (3*5 = 1 mod 7)
inv_fact[3] = 5*4 mod 7 = 6
inv_fact[2] = 6*3 mod 7 = 4
inv_fact[1] = 4*2 mod 7 = 1
inv_fact[0] = 1*1 mod 7 = 1

C(4,2) = fact[4] * inv_fact[2] * inv_fact[2]
       = 3 * 4 * 4 mod 7 = 6
```

The code puts this beside the formula: one forward loop, one inverse power,
one backward loop, then a constant-time query.

```python
MOD = 1_000_000_007

def combination_tables(limit):
    fact = [1] * (limit + 1)
    for i in range(1, limit + 1):
        fact[i] = fact[i - 1] * i % MOD

    inv_fact = [1] * (limit + 1)
    # One modular inverse at the largest factorial.
    inv_fact[limit] = pow(fact[limit], MOD - 2, MOD)
    for i in range(limit, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % MOD
    return fact, inv_fact

def n_choose_k(n, k, fact, inv_fact):
    if k < 0 or k > n:
        return 0
    return fact[n] * inv_fact[k] % MOD * inv_fact[n - k] % MOD

# For CSES, precompute once up to 1_000_000, then answer each query in O(1).
```

**Cost:** `O(M + log P)` preprocessing time, `O(M)` space, then `O(1)`
per query. **Watch:** Return `0` for `k<0` or `k>n`. `0!=1` makes
`C(n,0)=C(n,n)=1`. The inverse formula needs prime `P` and a nonzero
factorial modulo `P`; this table method assumes `M<P`. CSES has
`M=10^6<P=1_000_000_007`.

## 12. Arrangements with repeated letters

**Representative problem:** [CSES Creating Strings II](https://cses.fi/problemset/task/1715/).
Count distinct rearrangements of all characters in a string. If all `n`
letters were different, there would be `n!` orders. Swapping equal letters
does not produce a new string, so divide by each repeated letter's factorial.

```text
letters A, A, B
pretend the As are labelled A1, A2:
  A1 A2 B, A2 A1 B -> both appear as AAB
  A1 B A2, A2 B A1 -> both appear as ABA
  B A1 A2, B A2 A1 -> both appear as BAA
labelled count = 3! = 6; each visible word counted 2! times
distinct count = 3!/2! = 3
```

For the CSES example `aabac`, frequencies are `a:3, b:1, c:1`, so the
answer is `5!/(3!1!1!)=20`.

```python
from collections import Counter

def count_distinct_strings(s, fact, inv_fact):
    answer = fact[len(s)]
    for frequency in Counter(s).values():
        answer = answer * inv_fact[frequency] % MOD
    return answer

# Build fact, inv_fact once with combination_tables(len(s)) from section 11.
```

**Theorem:** `n! / (c1! c2! ...)`, also called a multinomial coefficient.
**Cost:** `O(n)` factorial preparation plus `O(n)` frequency count, `O(n)`
space. **Watch:** Divide for *every* repeated character; modulo `P`, division
uses inverse factorials. The method here needs `n<P`, as CSES guarantees.

## 13. Stars and bars: identical objects, labelled recipients

**Representative problem:** [CSES Distributing Apples](https://cses.fi/problemset/task/1716/).
Give `m` identical apples to `n` distinct children; a child may get zero.
We need nonnegative integer solutions to `x1+...+xn=m`.

```text
n=3 children, m=4 apples:
  ** | | **   -> (2,0,2)
  | *** | *   -> (0,3,1)

There are m stars and n-1 bars, total m+n-1 positions.
Choose which n-1 positions are bars (or which m are stars).
```

Therefore the answer is `C(m+n-1,n-1)`. For `n=3,m=2`, choose two bar
positions from four: `C(4,2)=6`, matching the six allocations.

```python
def distribute_apples(children, apples, fact, inv_fact):
    return n_choose_k(children + apples - 1, children - 1,
                      fact, inv_fact)

# Build tables through children + apples - 1 with combination_tables(...).
```

**Cost:** `O(n+m)` preparation, `O(1)` query, `O(n+m)` space. **Watch:**
Children are distinguishable; apples are not. If every child needed at least
one apple, give one to each first and apply the formula to `m-n` remaining.

## 14. Complement counting: Two Knights

**Representative problem:** [CSES Two Knights](https://cses.fi/problemset/task/1072/).
For every board size `k`, count unordered placements of two knights where
they do not attack. Count *all* pairs of cells, then subtract attacking pairs.

```text
all placements = C(k^2, 2)

An attacking pair fits inside a 2x3 or 3x2 rectangle:
  K . .         K .
  . . K         . .
                . K

Each such rectangle has exactly 2 diagonal attacking pairs.
Number of 2x3 rectangles = (k-1)(k-2).
Same number of 3x2 rectangles.
bad pairs = 2*(k-1)*(k-2) + 2*(k-1)*(k-2)
          = 4*(k-1)*(k-2).
```

The diagram marks one example pair per orientation; its rectangle also has
the mirrored pair. No attacking pair is counted twice because its bounding
rectangle is exactly `2x3` or `3x2`.

```python
def non_attacking_knights(k):
    cells = k * k
    all_pairs = cells * (cells - 1) // 2
    bad_pairs = 4 * (k - 1) * (k - 2) if k >= 2 else 0
    return all_pairs - bad_pairs

# CSES prints non_attacking_knights(k) for k = 1..n.
```

**Cost:** `O(1)` per board size; `O(n)` to print all sizes. **Watch:**
Knights are indistinguishable, so use `C(k^2,2)`, not `k^2*(k^2-1)`.
There is no modulus in this problem; Python integers handle the result.

## 15. Inclusion-exclusion: Prime Multiples

**Representative problem:** [CSES Prime Multiples](https://cses.fi/problemset/task/2185/).
Among `1..n`, count values divisible by at least one of `k` distinct primes.
Simply adding `n//p` counts numbers divisible by several primes repeatedly.

```text
n=20, primes 2 and 5:
multiples of 2: floor(20/2) = 10
multiples of 5: floor(20/5) = 4
overlap:        floor(20/10)= 2  (10 and 20)
union = 10 + 4 - 2 = 12
```

For three sets, add the three single counts, subtract all three pair
overlaps, and add back the triple overlap. Generally each nonempty subset
contributes `(+/-) floor(n / product_of_its_primes)`; odd subset size is
positive, even size is negative. The product equals the LCM because the
given primes are distinct.

```python
def count_prime_multiples(n, primes):
    answer = 0

    def visit(index, product, chosen):
        nonlocal answer
        for i in range(index, len(primes)):
            p = primes[i]
            if product > n // p:   # new product exceeds n; no multiples
                continue
            new_product = product * p
            contribution = n // new_product
            answer += contribution if chosen % 2 == 0 else -contribution
            visit(i + 1, new_product, chosen + 1)

    visit(0, 1, 0)
    return answer
```

**Why the signs work:** A number divisible by exactly `r` listed primes is
counted `C(r,1)-C(r,2)+...+(-1)^(r+1)C(r,r)=1` time.
**Cost:** At most `O(k*2^k)` with this simple DFS representation; `O(k)`
recursion space. With `k<=20`, a subset search is feasible conceptually, but
Python may need careful implementation under CSES's 1-second limit.
**Watch:** Check `product > n//p` *before* multiplying. For non-prime or
non-coprime inputs, replace products with LCMs when counting overlaps.

## Mixed recall: can you choose the method?

1. An array contains negative values; count sums divisible by `n`. Name the
   prefix state and explain `seen[0]=1`.
2. For `[12,18,25]`, find the largest pair GCD without listing all pairs.
3. Explain why `25!` has six trailing zeros but only five multiples of `5`.
4. Explain the two independent conditions for Coin Piles.
5. Show why `C(5,2)=10` by both Pascal's recurrence and factorials.
6. Give the one situation where reducing an exponent modulo `P-1` needs a
   separate base check.
7. For `aabc`, explain why `4!` overcounts each visible arrangement.
8. Draw a stars-and-bars line for 4 apples shared by 3 children; read its
   allocation in both directions.
9. On a `3x3` board, compute all knight pairs, attacking pairs, then valid
   pairs.
10. For `n=30` and primes `2,3,5`, write the seven signed terms of
    inclusion-exclusion before calculating them.

Revision cycle: today explain each idea aloud; after 2 days rewrite the
short snippets; after 7 days solve one mixed problem without its topic label;
after 21 days repeat the ones you missed. Keep a personal bug note beneath
the relevant section when a mistake recurs.
