from bisect import bisect_left
from os import environ, listdir

source = environ.get("MAKEFUN_INPUT_DIR", "/input")
target = environ.get("MAKEFUN_OUTPUT_DIR", "/output")
name, = listdir(source)
with open(f"{source}/{name}", "rb") as data, open(f"{target}/{name[:-3]}.out", "w") as output:
    for _ in range(int(data.readline())):
        data.readline()
        tails = []
        for value in map(int, data.readline().split()):
            if not tails or value > tails[-1]:
                tails.append(value)
            else:
                tails[bisect_left(tails, value)] = value
        print(len(tails), file=output)
