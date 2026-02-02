"""
Recursion Assignment Starter Code
Complete the recursive functions below to analyze the compromised file system.
"""

import os

# ============================================================================
# PART 1: RECURSION WARM-UPS
# ============================================================================

def sum_list(numbers):
    """
    Recursively calculate the sum of a list of numbers.
    """
    # Base Case
    if not numbers:
        return 0
    # Recursive Case
    return numbers[0] + sum_list(numbers[1:])


def count_even(numbers):
    """
    Recursively count how many even numbers are in a list.
    """
    if not numbers:
        return 0
    
    is_even = 1 if numbers[0] % 2 == 0 else 0
    
    return is_even + count_even(numbers[1:])


def find_strings_with(strings, target):
    """
    Recursively find all strings that contain a target substring.
    """
    if not strings:
        return []
    rest_of_results = find_strings_with(strings[1:], target)

    if target in strings[0]:
        return [strings[0]] + rest_of_results
    else:
        return rest_of_results


# ============================================================================
# PART 2: COUNT ALL FILES
# ============================================================================

def count_files(directory_path):
    """
    Recursively count all files in a directory and its subdirectories.
    """
    try:
        items = os.listdir(directory_path)
    except FileNotFoundError:
        return 0

    total_count = 0
    
    for item in items:
        # Create full path using os.path.join (Crucial for recursion!)
        item_path = os.path.join(directory_path, item)
        
        if os.path.isfile(item_path):
            # Base Case: It's a file, count it
            total_count += 1
        elif os.path.isdir(item_path):
            # Recursive Case: It's a directory, add its count
            total_count += count_files(item_path)
            
    return total_count


# ============================================================================
# PART 3: FIND INFECTED FILES
# ============================================================================

def find_infected_files(directory_path, extension=".encrypted"):
    """
    Recursively find all files with a specific extension in a directory tree.
    """
    try:
        items = os.listdir(directory_path)
    except FileNotFoundError:
        return []

    infected_paths = []
    
    for item in items:
        item_path = os.path.join(directory_path, item)

        if os.path.isfile(item_path):
            if item_path.endswith(extension):
                infected_paths.append(item_path)
        
        elif os.path.isdir(item_path):
            infected_paths.extend(find_infected_files(item_path, extension))
            
    return infected_paths

# ============================================================================
# TESTING & BENCHMARKING
# ============================================================================

if __name__ == "__main__":
    print("RECURSION ASSIGNMENT - STARTER CODE")
    print("Running tests...\n")
  
    print("Total files (Test Case 1):", count_files("test_cases/case1_flat")) 
    print("Total files (Test Case 2):", count_files("test_cases/case2_nested")) 
    print("Total files (Test Case 3):", count_files("test_cases/case3_infected")) 

    print("Total Infected (Test Case 1):", len(find_infected_files("test_cases/case1_flat")))
    print("Total Infected (Test Case 2):", len(find_infected_files("test_cases/case2_nested")))
    print("Total Infected (Test Case 3):", len(find_infected_files("test_cases/case3_infected")))

    # ========================================================================
    # RANSOMWARE INCIDENT REPORT
    # ========================================================================
    print("\n" + "="*60)
    print("--- INCIDENT REPORT: BREACH ANALYSIS ---")
    
    breach_root = "breach_data"
    
    if os.path.exists(breach_root):
        infected_list = find_infected_files(breach_root)

        print(f"Total Compromised Files: {len(infected_list)}")
        print("-" * 60)
        
        print("LOCATIONS OF ENCRYPTED FILES:")
        for file_path in infected_list:
            print(f"- {file_path}")
            
    else:
        print(f"Error: The directory '{breach_root}' does not exist.")
        print("Please run the generator script first.")
        
    print("="*60)
    
    # ========================================================================
    # DEPARTMENT BREAKDOWN
    # ========================================================================
    print("\n" + "="*60)
    print("--- DEPARTMENT BREAKDOWN ---")
    
    departments = ["Marketing", "Sales", "Finance", "HR", "Creative", "Operations"]
    
    breach_root = "breach_data"
    
    if os.path.exists(breach_root):
        for dept in departments:
            dept_path = os.path.join(breach_root, dept)
            
            if os.path.exists(dept_path):
                infected_count = len(find_infected_files(dept_path))
                print(f"Department: {dept:<12} | Infected Files: {infected_count}")
            else:
                print(f"Department: {dept:<12} | [Folder not generated in this run]")
    
    print("="*60)
    
