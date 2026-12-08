import os


def dynamicArray(n, queries):
    # Process type 1 (append) and type 2 (query) operations using XOR indexing.
    seq_list = [[] for _ in range(n)]
    last_answer = 0
    answers = []

    for q_type, x, y in queries:
        idx = (x ^ last_answer) % n
        if q_type == 1:
            seq_list[idx].append(y)
        elif q_type == 2:
            last_answer = seq_list[idx][y % len(seq_list[idx])]
            answers.append(last_answer)

    return answers


if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()
    n = int(first_multiple_input[0])
    q = int(first_multiple_input[1])

    queries = []
    for _ in range(q):
        queries.append(list(map(int, input().rstrip().split())))

    result = dynamicArray(n, queries)

    if 'OUTPUT_PATH' in os.environ:
        with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
            fptr.write('\n'.join(map(str, result)) + '\n')
    else:
        print('\n'.join(map(str, result)))
