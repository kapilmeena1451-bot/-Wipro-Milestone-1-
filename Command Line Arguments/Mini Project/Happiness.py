import sys

args = sys.argv[1:]
like = set(args[0].split('-'))
dislike = set(args[1].split('-'))
given = args[2].split('-')

happiness = 0
for num in given:
    if num in like:
        happiness += 1
    elif num in dislike:
        happiness -= 1

print(happiness)