import os


def diagonalDifference(arr):
    # Return the absolute difference between primary and secondary diagonal sums.
    n = len(arr)
    primary_sum = 0
    secondary_sum = 0

    for i in range(n):
        primary_sum += arr[i][i]
        secondary_sum += arr[i][n - 1 - i]

    return abs(primary_sum - secondary_sum)


if __name__ == '__main__':
    n = int(input().strip())
    arr = []
    for _ in range(n):
        arr.append(list(map(int, input().rstrip().split())))

    result = diagonalDifference(arr)

    if 'OUTPUT_PATH' in os.environ:
        with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
            fptr.write(str(result) + '\n')
    else:
        print(result)
