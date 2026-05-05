# write your code here
    # Step 3: Check if the student failed any course (marks < 40)
    failed = False
    for m in marks:
        if m < 40:
            failed = True
            break

    if failed:
        print("Fail")
    else:
        # Step 4: Calculate aggregate percentage
        total_marks = sum(marks)
        aggregate_percentage = total_marks / n
        
        # Step 5: Determine the grade
        if aggregate_percentage > 75:
            grade = "Distinction"
        elif 60 <= aggregate_percentage < 75:
            grade = "First Division"
        elif 50 <= aggregate_percentage < 60:
            grade = "Second Division"
        elif 40 <= aggregate_percentage < 50:
            grade = "Third Division"
        else:
            # This handles cases where average is < 40 but individual marks were >= 40
            # though usually unlikely given the "Fail" rule.
            grade = "Fail"

        # Step 6: Print results formatted as requested
        print(f"Aggregate Percentage: {aggregate_percentage:.2f}")
        print(f"Grade: {grade}")

except ValueError:
    # Handles potential non-integer inputs
    pass