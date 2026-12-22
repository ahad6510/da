def spade(sequences, min_sup):
    # Build vertical id-list: item -> set of (sequence_id, event_id)
    vertical = {}
    for sid, seq in enumerate(sequences):
        for eid, itemset in enumerate(seq):
            for item in itemset:
                vertical.setdefault(item, set()).add((sid, eid))

    def support(idlist):
        return len({sid for sid, eid in idlist})

    frequent = {}

    def dfs(prefix, idlist):
        last_event = prefix[-1]
        last_item = max(last_event)

        # 1. Itemset extension: add item to the same event
        for item, item_idlist in vertical.items():
            if item <= last_item:
                continue
            new_idlist = idlist & item_idlist
            s = support(new_idlist)
            if s >= min_sup:
                new_prefix = prefix[:-1] + (last_event + (item,),)
                frequent[new_prefix] = s
                dfs(new_prefix, new_idlist)

        # 2. Sequence extension: add item as a new event
        for item, item_idlist in vertical.items():
            by_sid = {}
            for sid, eid in item_idlist:
                by_sid.setdefault(sid, []).append(eid)
            new_idlist = set()
            for sid, eid in idlist:
                for eid2 in by_sid.get(sid, []):
                    if eid2 > eid:
                        new_idlist.add((sid, eid2))
            s = support(new_idlist)
            if s >= min_sup:
                new_prefix = prefix + ((item,),)
                frequent[new_prefix] = s
                dfs(new_prefix, new_idlist)

    # Initial frequent 1-sequences
    for item, idlist in vertical.items():
        s = support(idlist)
        if s >= min_sup:
            prefix = ((item,),)
            frequent[prefix] = s
            dfs(prefix, idlist)

    return frequent


# Example sequences: each sequence is a list of itemsets
sequences = [
    [{'a'}, {'b'}, {'c'}],
    [{'a'}, {'c'}, {'d'}],
    [{'a', 'b'}, {'c'}],
    [{'b'}, {'c'}, {'d'}],
]
min_sup = 2
patterns = spade(sequences, min_sup)

print("Name: Mohd Ayan (24BCD049)")
print("-" * 40)
print(f"Minimum support = {min_sup}")
print("Frequent Sequential Patterns:")
for pattern, sup in sorted(patterns.items(), key=lambda x: (len(x[0]), x[0])):
    shown = " -> ".join("{" + ",".join(sorted(ev)) + "}" for ev in pattern)
    print(f"{shown:<18} Support: {sup}")
print(f"Total frequent patterns: {len(patterns)}")




