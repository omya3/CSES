import sys

# Ensure execution parameters match CSES specifications
MOD = 10**9 + 7
MAX = 10**6

def mod_inv(base, exp):
    """
    Calculates (base^exp) % MOD using Binary Exponentiation.
    
    VISUALIZING FERMAT'S LITTLE THEOREM (FLT):
    -------------------------------------------------------------------------
    Our Goal: Perform division in modular arithmetic -> Compute (1 / X) % M.
    Fractions do not exist in modulo spaces. We need a 'Modular Inverse'.
    
    1. Imagine a loop clock with M hours (where M is a prime number like 10^9+7).
    2. FLT proves that jumping around this clock by multiplying any number X 
       by itself M-1 times brings you perfectly back to 1.
       
       X^(M-1) ≡ 1 (mod M)
       
    3. If we split this equation algebraically:
       X * [ X^(M-2) ] ≡ 1 (mod M)
       
    4. By definition, any number multiplied by its inverse equals 1.
       Therefore, the Modular Inverse of X is:
       Inverse(X) = X^(M-2) % M
       
    This function computes that massive exponent (M-2) in just O(log M) steps 
    by squaring the base and checking the bits of the exponent.
    -------------------------------------------------------------------------
    """
    res = 1
    base %= MOD
    while exp > 0:
        # If the current bit of the exponent is 1, multiply the current base
        if exp & 1:
            res = (res * base) % MOD
        # Square the base for the next bit position
        base = (base * base) % MOD
        # Bitwise shift or integer floor division to process the next bit
        exp //= 2  
    return res

def precompute_fact():
    # Initialize list of zeros up to MAX
    fact = [0] * (MAX + 1)
    fact[0] = 1
    # Loop must start at 1 to prevent fact[-1]*0 from destroying the base case
    for i in range(1, MAX + 1):
        fact[i] = (fact[i - 1] * i) % MOD
    return fact

def main():
    # Fast I/O: Read all inputs from standard input at once
    input_data = sys.stdin.read().split()
    if not input_data:
        return
    
    # Precompute factorials once before processing queries
    fact = precompute_fact()
    
    num_queries = int(input_data[0])
    output = []
    
    # Pointer to track position in the input buffer
    idx = 1
    for _ in range(num_queries):
        a = int(input_data[idx])
        b = int(input_data[idx+1])
        idx += 2
        
        # Edge case constraint checking
        if b > a:
            output.append("0")
            continue
        
        # Formula: a! / (b! * (a-b)!)
        num = fact[a]
        
        # Using Fermat's Little Theorem to convert division into multiplication
        b_inv = mod_inv(fact[b], MOD - 2)
        a_minus_b_inv = mod_inv(fact[a - b], MOD - 2)
        
        den_inv = (b_inv * a_minus_b_inv) % MOD
        res = (num * den_inv) % MOD
        
        output.append(str(res))
        
    # Print all answers separated by newlines
    sys.stdout.write("\n".join(output) + "\n")

if __name__ == "__main__":
    main()
