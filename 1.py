from copy import deepcopy

L1 = [1, 2, ["a", "b", [True, False]]]
# L2 = [] + L1  # Shallow copy
# L2 = L1[:]  # Shallow copy
# L2 = []
# for i in L1:
#     L2.append(i)
L2 = deepcopy(L1)

L2.append(4)
L2[2][2].append(None)
print(L1)
print(L2)
