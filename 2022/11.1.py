import re

monkeys = []

with open("11.txt") as f:
    _id = 0
    for line in f:
        x = line.strip()

        if x.startswith("Starting"):
            monkeys.append({
                "items": [[_id + i, int(x)] for i, x in enumerate(re.findall(r"\d+", x))],
                "processed": 0,
            })
            _id += len(monkeys[-1]["items"])
        elif x.startswith("Oper"):
            monkeys[-1]["op"] = op = x.split("=").pop().strip()
        elif x.startswith("Test"):
            monkeys[-1]["test"] = int(x.split().pop())
        elif x.startswith("If true"):
            monkeys[-1]["true"] = int(x.split().pop())
        elif x.startswith("If false"):
            monkeys[-1]["false"] = int(x.split().pop())

#next_items = [[] for _ in range(len(monkeys))]

# ideas for part 2: look for repeating cycle of some sort?
# i.e. for a particular item, analyze how it moves thru the chart since
# each item is independent. OR serialize all ids and see if they repeat.
# conclusion: i don't see much pattern after 100 rounds or so.

# how about doing some division that doesn't change
# the overall passing pattern to keep the values manageable, not sure what
# this might be though--it would probably not be a single global div, might
# need to be on a per-monkey basis.

# could sort of brute force to see if there's some global division instead
# of // 3 that still yields the same overall counts? seems no.

# instead of 'after round 1000 increments' we could find some other increment
# that repeats in items inspected gaps, so we can multiply out?

# note that the "throws" are edges in a graph.

# could look to see under which values items are passed to each neighbor
# for example, if items of the same ids are always passed to the same neighbor,
# or if there's a repeating pattern of that. when monkey X sees item X dont bother processing it or something...?

# Also the old * old and other multiplications are where things really blow up, so focus on that. CONFIRMED: if we can get rid of the exponential, then it becomes tractable.

# also interesting: all 'divisible by' are primes, so 'true' is a rarer branch,
# and if we can quickly determine if something is divisble by that prime without
# actually doing mod, which i think is the slow part (probs any op is slow),
# then it's ok if numbers get really large (although these numbers are getting
# REALLY large so maybe this is not it).

# idea: what if we can "reset" to a certain value whenever we hit a prime?
# maybe if we get old * old on monkey 2, and the branch is true, we can then
# set the value to 13 without disruption?

# idea can we just truncate numbers after some point or apply some modulo? seems unlikely?

# i see some dupes in the input data suggesting that maybe we can just run 
# one number through the process and use a lookup table for the rest?
# nah, this won't work, even 1 number blowing up is a TLE. 

ii = 0
states = set()
for _ in range(1000):
    #if ii % 100 == 0:
    #    print(ii)
    #ii += 1
    for m in monkeys:
        #print(str(ii) +" " + "_"*50)
        m["processed"] += len(m["items"])
        for i, (_id, item) in enumerate(m["items"]):
            lhs, rhs = re.split(r"[+*]", m["op"])
            lhs = item if "old" in lhs else int(lhs)
            rhs = item if "old" in rhs else int(rhs)
            #print("  ", item)
    
            if "+" in m["op"]:
                item = lhs + rhs
            else:
                item = lhs * rhs
    
            #print("  ", item)
            #item //= 3
            #print("  ", item)
    
            if item % m["test"] == 0:
                monkeys[m["true"]]["items"].append([_id, item])
                #print("  throw to true", m['true'])
            else:
                monkeys[m["false"]]["items"].append([_id, item])
                #print("  throw to false", m['false'])
    
        m["items"] = []
    #for m in monkeys[:2]:
    #    print([x[0] for x in m['items']])
    #    print([x[1] for x in m['items']])
    #print()

    #import json
    #print(json.dumps(monkeys))

#for i, x in enumerate(monkeys):
#    print(i)
#    for k,v in x.items():
#        print("  ", f"{k}:",v)
#    print()

x, y = [x["processed"] for x in sorted(monkeys, key=lambda x: -x["processed"])[:2]]
print(x * y )
#== 2713310158:


