
# Sequential database
transactions = {
    1: [['A'], ['B'], ['C']],
    2: [['A'], ['B'], ['D']],
    3: [['A'], ['C'], ['D']],
    4: [['B'], ['C'], ['D']]
}

# Minimum support
min_support = 2

# Find frequent sequential patterns
def spade(data):
    items = set()

    # Find all items
    for sequence in data.values():
        for event in sequence:
            for item in event:
                items.add(item)

    patterns = []

    # Generate single-item patterns
    for item in items:
        count = 0

        for sequence in data.values():
            for event in sequence:
                if item in event:
                    count += 1
                    break

        if count >= min_support:
            patterns.append([item])

    # Generate two-item sequential patterns
    frequent = []

    for p in patterns:
        frequent.append(p)

    for a in items:
        for b in items:
            if a == b:
                continue

            count = 0

            for sequence in data.values():
                found_a = False
                found = False

                for event in sequence:
                    if a in event:
                        found_a = True
                    elif b in event and found_a:
                        found = True
                        break

                if found:
                    count += 1

            if count >= min_support:
                frequent.append([a, b])

    print("Frequent Sequential Patterns:")

    for p in frequent:
        print(p)

spade(transactions)
