from collections import Counter


def matchingStrings(stringList, queries):
    """Return how many times each string in queries appears in stringList."""
    freq = Counter(stringList)
    return [freq[q] for q in queries]
