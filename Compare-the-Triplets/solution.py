import os


def compareTriplets(a, b):
    # Compare triplets index by index and return [alice_score, bob_score].
    alice_score = 0
    bob_score = 0

    for alice_val, bob_val in zip(a, b):
        if alice_val > bob_val:
            alice_score += 1
        elif alice_val < bob_val:
            bob_score += 1

    return [alice_score, bob_score]


if __name__ == '__main__':
    a = list(map(int, input().rstrip().split()))
    b = list(map(int, input().rstrip().split()))

    result = compareTriplets(a, b)

    if 'OUTPUT_PATH' in os.environ:
        with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
            fptr.write(' '.join(map(str, result)) + '\n')
    else:
        print(' '.join(map(str, result)))
