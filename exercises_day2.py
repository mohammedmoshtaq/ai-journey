# Day 2 exercises - corrected

# ex 1: sum of list
numbers = [10, 25, 30, 45, 15]
total = 0
for n in numbers:
    total += n
print(f"Total: {total}")


# ex 2: countdown
count = 10
while count >= 1:
    print(count)
    count -= 1
print("Happy New Year!")


# ex 3: max value
scores = [78, 92, 65, 88, 95, 71]
max_score = scores[0]
for s in scores:
    if s > max_score:
        max_score = s
print(f"Max score: {max_score}")


# ex 4: discount 10%
prices = [100, 250, 80, 120]
discounted = []
for p in prices:
    discounted.append(p * 0.90)
print(discounted)


# ex 5: password attempt
attempt = 0
while attempt < 3:
    password = input("Enter your password: ")
    if password == "python123":
        print("Welcome!")
        break
    else:
        print("Password incorrect, try again.")
        attempt += 1

if attempt >= 3:
    print("Account locked.")