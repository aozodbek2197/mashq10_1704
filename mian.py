# 1-mashq
nums = [1, 2, 3]
print(len(nums) == len(set(nums)))
# 2-mashq
t = (1, 2, 3, 4)
print(tuple(x for x in t if x % 2 == 0))
# 3-mashq
words = ["ali", "vali"]
print({w: len(w) for w in words})
# 4-mashq
a = [1, 2, 3]
b = [2, 3, 4]
print([x for x in a if x in b])
# 5-mashq
d = {"a": {"b": 10}}
print(d["a"]["b"])
