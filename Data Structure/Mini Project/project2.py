# Project 2: Find the Runner-Up Score


scores = list(map(int, input("Enter the scores separated by spaces: ").split()))


unique_scores = list(set(scores))

unique_scores.sort(reverse=True)

print("Runner-up score:", unique_scores[1])