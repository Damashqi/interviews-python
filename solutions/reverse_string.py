# ##### What this tests

# Control flow

# Stack vs loop thinking

# Awareness of performance

# ##### Good signals

# Avoids exponential recursion

# Can explain call stack or loop state

# Clean base cases

# ##### Red flags

# Infinite recursion

# Can’t explain base case

# Blind copying of known patterns

def reverse_string(s: str) -> str:
    # Using a loop to build reversed string
    reversed_s = ""
    for char in s:
        reversed_s = char + reversed_s
    return reversed_s

def reverse_string_recursive(s: str) -> str:
  if len(s) == 0:
    return s
  return reverse_string_recursive(s[1:]) + s[0]