import sys


data = sys.stdin.read().strip().split()
if len(data) < 2:
    try:
        data = input().strip().split()
    except EOFError:
        sys.exit()

if len(data) < 2:
    sys.exit()

try:
    x, y = map(int, data[:2])
except ValueError:
    sys.exit()

print("Yes" if x >= y else "No")