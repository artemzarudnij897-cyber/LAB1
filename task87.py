a = int(input())
b = int(input())
remained = a % b
is_not_divisible = (remained + b - 1) // b
answers = ["YES", "NO"]
print(answers[is_not_divisible])