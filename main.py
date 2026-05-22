def fibonacci(n):
    # Base cases: return 0 for the first term, 1 for the second term
    if n <= 1:
        return n
    else:
        # Recursive step: sum of the two preceding numbers
        return fibonacci(n - 1) + fibonacci(n - 2)

# Get user input for the number of terms
n_terms = int(input("How many terms? "))

# Check if the number of terms is valid
if n_terms <= 0:
    print("Please enter a positive integer.")
else:
    print("Fibonacci sequence:")
    for i in range(n_terms):
        print(fibonacci(i), end=" ")