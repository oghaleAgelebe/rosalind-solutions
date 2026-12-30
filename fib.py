numbers = open("C:/Users/Dell/Downloads/rosalind_fib.txt").read().split()
n = int(numbers[0])
k = int(numbers[1])
two_months_ago = 1
last_month = 1
for month in range(3, n + 1):
    total = last_month + k * two_months_ago
    two_months_ago = last_month
    last_month = total
out = open("C:/Users/Dell/Downloads/answer.txt", "w")
out.write(str(last_month))
out.close()
