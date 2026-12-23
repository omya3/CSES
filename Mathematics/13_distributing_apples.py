def solve():
    # Fix 1: Properly read space-separated inputs on the same line
    n, m = map(int, input().split())
    
    # Fix 2: Set accurate integer value for the CSES modulo requirement
    MOD = 1_000_000_007

    LIMIT = m + n
    fact = [1] * (LIMIT + 1) 

    for i in range(2, LIMIT + 1):
        fact[i] = (fact[i - 1] * i) % MOD

    inv_fact = [1] * (LIMIT + 1)
    inv_fact[LIMIT] = pow(fact[LIMIT], MOD - 2, MOD)

    for i in range(LIMIT, 0, -1):
        inv_fact[i - 1] = ((inv_fact[i]) * i) % MOD

    total_slots = n + m - 1
    chosen_apple = m
    remaining_bars = n - 1

    if chosen_apple < 0 or chosen_apple > total_slots:
        print(0)
        return

    ans = fact[total_slots]
    ans = (ans * inv_fact[chosen_apple]) % MOD
    ans = (ans * inv_fact[remaining_bars]) % MOD

    print(ans)
    

if __name__ == "__main__":
    solve()
