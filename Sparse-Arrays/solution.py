from collections import Counter
import os


def matchingStrings(stringList, queries):
    # Count string frequencies once in a hash map for fast query lookups.
    freq = Counter(stringList)
    return [freq[q] for q in queries]


if __name__ == '__main__':
    stringList_count = int(input().strip())
    stringList = []
    for _ in range(stringList_count):
        stringList.append(input().rstrip())

    queries_count = int(input().strip())
    queries = []
    for _ in range(queries_count):
        queries.append(input().rstrip())

    res = matchingStrings(stringList, queries)

    if 'OUTPUT_PATH' in os.environ:
        with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
            fptr.write('\n'.join(map(str, res)) + '\n')
    else:
        print('\n'.join(map(str, res)))
