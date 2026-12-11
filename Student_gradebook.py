# Student Gradebook & Score Analyzer

# TODO 1: Set up an empty list to store scores and a flag/loop that keeps asking
#         for input until the user types "done" (case-insensitive).

# TODO 2: Inside the loop, convert non-"done" input to a decimal number safely.
#         Reject non-numeric entries and any score below 0 or above 100 with
#         clear error messages, and append valid scores to the list.

# TODO 3: After the loop ends, check if the scores list is empty. If it is,
#         print a message saying no scores were entered and skip the rest.

# TODO 4: Otherwise, initialize trackers for total score, highest score,
#         lowest score, and passing score count (70 or higher), then loop
#         through the list once to update all four trackers.

# TODO 5: After the loop, calculate the class average and the pass rate
#         percentage using the total number of scores.

# TODO 6: Print a neatly aligned summary displaying total scores entered,
#         class average (2 decimal places), highest score, lowest score,
#         and pass rate percentage.

scores = []


done_grading = False


while done_grading != True:
    score_entry = input("Enter student grade or type done to finish adding grades")
    if score_entry.casefold() == "done":
        done_grading = True
    else:
        try:
            score_entry = float(score_entry)
            if score_entry < 0 or score_entry > 100:
                print("please enter a valid score between 0-100")
            else:
                scores.append(score_entry)
        except ValueError:
            print("You must enter numeric values only or type done to continue")

if not scores:
    print("Nothing was added to the list")
else:
    total_scores = 0

    lowest_score = scores[0]

    highest_score = scores[0]

    passing_score = 0

    for score in scores:
        total_scores += score

        if score < lowest_score:
            lowest_score = score

        if score > highest_score:
            highest_score = score

        if score >= 70:
            passing_score += 1

    average_score = total_scores / len(scores)

    passing_score_percentage = (passing_score / len(scores)) * 100

    print(f"{'Summary':^30}")
    print(f"{'Total scores entered: ':<25} {len(scores)}")
    print(f"{'Class average score: ':<25} {average_score:.2f}")
    print(f"{'Lowest score':<25} {lowest_score}")
    print(f"{'Highest score: ':<25} {highest_score}")
    print(f"{'Pass rate percentage':<25} {passing_score_percentage:.1f}%")

