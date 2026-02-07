# ##### Follow-ups

# Why is naive recursion bad?

# How would you optimize it?

# Iterative vs recursive?

def fibonacci(n):
    a,b=0,1
    for _ in range(n): a,b=b,a+b
    return a
