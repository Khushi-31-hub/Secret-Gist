# main.py
import sys

def solve_test_cases(n):
    """
    Recursively processes 'n' test cases and returns a list of results.
    This function reads all input before returning, ensuring no output
    is printed prematurely.
    """
    # Base case: When all test cases have been processed, return an empty list.
    if n == 0:
        return []

    # --- Recursive Step ---
    try:
        # Read X, the expected number of integers.
        x_str = sys.stdin.readline()
        X = int(x_str.strip())

        # Read the line of space-separated integers.
        y_line = sys.stdin.readline()
        y_list = list(map(int, y_line.strip().split()))

        # Check if the actual count of integers matches X.
        if len(y_list) != X:
            current_result = -1
        else:
            # If counts match, perform the calculation.
            # 1. Filter the list to include only non-positive integers (Yn <= 0).
            non_positive_nums = filter(lambda y: y <= 0, y_list)
            
            # 2. Raise each filtered number to the power of four.
            powered_nums = map(lambda y: y**4, non_positive_nums)
            
            # 3. Sum the results.
            current_result = sum(powered_nums)

    except (ValueError, IndexError):
        # If any line is malformed (e.g., cannot be converted to int,
        # or a line is unexpectedly empty), the result is -1.
        current_result = -1

    # Process the remaining test cases recursively.
    remaining_results = solve_test_cases(n - 1)
    
    # Prepend the current result to the list of results from subsequent calls.
    return [current_result] + remaining_results

def main():
    """
    Main function to orchestrate the solution. It reads the total number of
    test cases and kicks off the recursive processing.
    """
    try:
        # Read N, the total number of test cases.
        num_test_cases_str = sys.stdin.readline()
        if not num_test_cases_str.strip():
            return
        N = int(num_test_cases_str.strip())
        
        # Get all results from the recursive function.
        results = solve_test_cases(N)
        
        # Print all collected results at once, each on a new line.
        if results:
            print(*results, sep='\n')

    except (ValueError, IOError):
        # Gracefully exit if the initial input for N is invalid or an IO error occurs.
        return

if __name__ == "__main__":
    main()
