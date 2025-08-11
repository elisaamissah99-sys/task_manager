# Ask user to input their score as a number
# If score is between 90 to 100 (inclusive) print grade A
# If score is between 80 to 89 (inclusive) print grade B
# If score is betwwen 70 to 79 (inclusive) print grade C
# If score is between 60 to 69 (inclusive) print grade D
# If score is between 50 to 59 (inclusive) print grade F

score_input = int(input("input score"))
score = int(score_input)

if score >= 90 and score <= 100:
    print("Grade A")
if score >= 80 and score <= 89:
    print("Grade B") 
if score >= 70 and score <= 79:
    print("Grade C")
if score >= 60 and score <= 69:
    print("Grade D")
if score >= 50 and score <= 59:
    print("Grade F")