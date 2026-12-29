lines = open("C:/Users/Dell/Downloads/rosalind_subs.txt").read().split()
s = lines[0]
t = lines[1]
positions = []
for i in range(len(s) - len(t) + 1):
    if s[i:i+len(t)] == t:
        positions.append(str(i + 1))
out = open("C:/Users/Dell/Downloads/answer.txt", "w")
out.write(" ".join(positions))
out.close()