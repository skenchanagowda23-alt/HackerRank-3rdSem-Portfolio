def timeConversion(s):
    """Convert 12-hour AM/PM time string 'hh:mm:ssAM/PM' to 24-hour 'HH:MM:SS'."""
    period = s[-2:]
    hour = int(s[:2])
    rest = s[2:-2]

    if period == "AM":
        if hour == 12:
            hour = 0
    else:  # period == "PM"
        if hour != 12:
            hour += 12

    return f"{hour:02d}{rest}"
