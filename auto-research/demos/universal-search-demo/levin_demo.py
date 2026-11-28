#!/usr/bin/env python3
"""
Minimal finite Levin-style universal search for residual-zero SAT solvers
on tiny instances.  Demonstrates the schedule; does not claim to solve P vs NP.
"""

import itertools
import time

# Toy residual: a tree is accepted if it correctly solves a small set of CNFs
# within a polynomial step bound (here just "returns the right answer").

def eval_2sat(clauses, assignment):
    """Evaluate a 2-CNF under a complete assignment."""
    for c in clauses:
        if not any(assignment[abs(lit)-1] == (lit > 0) for lit in c):
            return False
    return True

def brute_2sat(clauses, n):
    """Exponential residual (for comparison)."""
    for bits in itertools.product([False, True], repeat=n):
        if eval_2sat(clauses, bits):
            return True
    return False

# Generating morphisms: identity and a trivial "unit-propagation" style step
def propose_trees(max_len):
    """Enumerate short construction trees (words over a tiny alphabet)."""
    alphabet = ["id", "unit", "scc"]
    for length in range(1, max_len+1):
        for word in itertools.product(alphabet, repeat=length):
            yield word

def residual(tree, clauses, n):
    """Toy residual: accept only the 'scc' or 'unit' trees on these 2-CNF instances."""
    # In a real system this would decode the tree to a TM and run it.
    if "scc" in tree or "unit" in tree:
        return brute_2sat(clauses, n)  # pretend the base case solved it
    return None  # reject

def levin_search(instances, max_len=3, time_budget=2.0):
    """Interleave enumeration by length; stop at first residual-zero tree or budget."""
    start = time.time()
    examined = 0
    for tree in propose_trees(max_len):
        examined += 1
        if time.time() - start > time_budget:
            return None, examined
        # Test on all instances
        ok = True
        for clauses, n, expected in instances:
            ans = residual(tree, clauses, n)
            if ans is None or ans != expected:
                ok = False
                break
        if ok:
            return tree, examined
    return None, examined

if __name__ == "__main__":
    # Three tiny satisfiable / unsatisfiable 2-CNFs
    instances = [
        ([[1, 2], [-1, 2]], 2, True),
        ([[1], [-1]], 1, False),
        ([[1, -2], [2, 3], [-3, 1]], 3, True),
    ]
    print("Starting finite Levin search (max tree length 3)...")
    tree, examined = levin_search(instances, max_len=3, time_budget=1.0)
    if tree:
        print(f"Accepted tree: {tree} after examining {examined} candidates")
    else:
        print(f"No residual-zero tree found within budget ({examined} examined)")
    print("Demo complete.  See README for relation to the full overnight meta-search.")
