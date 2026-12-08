import os


def timeConversion(s):
    # Convert 12-hour AM/PM time string ('hh:mm:ssAM/PM') to 24-hour 'HH:MM:SS'.
    period = s[-2:]
    hour = int(s[:2])
    rest = s[2:-2]

    if period == 'AM':
        if hour == 12:
            hour = 0
    else:
        if hour != 12:
            hour += 12

    return f'{hour:02d}{rest}'


if __name__ == '__main__':
    s = input().strip()
    result = timeConversion(s)

    if 'OUTPUT_PATH' in os.environ:
        with open(os.environ['OUTPUT_PATH'], 'w') as fptr:
            fptr.write(result + '\n')
    else:
        print(result)
