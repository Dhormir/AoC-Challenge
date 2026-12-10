import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description = "Advend of Code first Puzzle")


parser.add_argument('--filename', nargs = '*', type = Path, 
                     help = "Input filename")

# parse the arguments from standard input
args = parser.parse_args()

def read(filename) -> list[int]:
    ids = None
    with open(filename, "r") as file:
        ids = list(map(lambda x: int(x.strip('\n')), file.readlines()))
    return ids

# read(args.filename)
filename = args.filename.pop()
ids = read(filename)
ids.sort()

counter = {}
ids_set = set(ids)
for id_ in ids_set:
    while id_ in ids:
        ids.remove(id_)
        if id_ not in counter.keys():
            counter[id_] = 0
        counter[id_] += 1


top_three = []
for i in range(3):
    top_key = max(counter, key=counter.get)
    top_three.append(top_key)
    counter.pop(top_key)

print(top_three)
print(top_three[0] * top_three[1] * top_three[2])

bottom_three = []
for i in range(3):
    bottom_key = min(counter, key=counter.get)
    bottom_three.append(bottom_key)
    counter.pop(bottom_key)

print(bottom_three)
print(bottom_three[0] * bottom_three[1] * bottom_three[2])
