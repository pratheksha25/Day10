from collections import defaultdict
a=defaultdict(list)
words=["cat","apple","rat","orange","dog","banana"]
for i in words:
    a[len(i)].append(i)
print(list(a.values()))
#anagram
grp_ana=defaultdict(list)
words=["eat","tea","tan","ate","nat","bat"]
for i in words:
    key=''.join(sorted(i))
    grp_ana[key].append(i)
print(grp_ana)
print(list(grp_ana.values()))