# Start with this list
scores = [88, 92, 75, 60, 95, 82, 70, 91, 55, 78]

# 1. Print the highest and lowest score (without sort — use max() and min())
# 2. Print the average score (round to 2 decimal places)
# 3. Sort ascending and print
# 4. Add score 85 to the end
# 5. Remove the lowest score from the list
# 6. Print how many students scored above 80
#    (use a loop — don't count manually)


print(f"max number: {max(scores)} & min number: {min(scores)}")

sorted_list = scores.sort()
print(scores)

scores.append(85)
print(scores)


print(f"Sum: {sum(scores)/len(scores):.2f}")


lowest_score = min(scores)
scores.remove(lowest_score)
print(scores)


count = 0

for num in scores:
    if num>80:
        count =+1

print(f"Students are in above: {count}")