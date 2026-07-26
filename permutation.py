
import itertools

def permutation(letters):
    perms = set(itertools.permutations(letters))
    count=0
    for perm in perms:
        _perm ="".join(perm)
        print(_perm)
        count+=1
    print(count)

permutation(['b','o','b','a'])



