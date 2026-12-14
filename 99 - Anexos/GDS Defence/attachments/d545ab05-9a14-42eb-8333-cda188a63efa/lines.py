import sys

if len(sys.argv) > 2:
    sys.exit('Too many arguments')
if len(sys.argv) <= 1:
    sys.exit('Too few arguments')

if '.py' not in sys.argv[1]:
    sys.exit('It not a python file')

try:
    file = open(sys.argv[1], "r")
except FileNotFoundError:
    sys.exit('File not Found')

lines = 0

for l in file.read().splitlines():
    if len(l.strip()) == 0:
        continue
    if not l.strip().startswith('#'):
        lines += 1
print(lines)
