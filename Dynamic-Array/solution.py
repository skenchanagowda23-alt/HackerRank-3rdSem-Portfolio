def dynamicArray(n, queries):
    """Process type 1 and type 2 dynamic array queries and return type 2 outputs."""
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
