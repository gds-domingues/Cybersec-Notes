import re

find_work_times = lambda x: re.findall(r"^\d.*\b(?= to)|(?<=to\s).*?[a-z]\b", x, re.IGNORECASE)
has_mins_regex = lambda x: re.match(r"^(1[0-2]|0?[1-9]):([0-5]?[0-9])$", x)
has_hours_regex = lambda x: re.match(r"^(1[0-2]|0?[1-9])", x)

def main():
    hours: str = input("Hours: ").strip()
    print(convert(hours))

def handle_has_mins_AM(minutes: re.Match[str], work_hours: list[str]) -> list[str]:

    group_1: int = int(minutes.group(1))
    group_2: int = int(minutes.group(2))

    if group_1 < 1 or group_1 > 12:
        raise ValueError

    elif group_1 == 12:
        return [*work_hours, f"00:{group_2}"]

    elif group_1 <= 9:
        return [*work_hours, f"0{group_1}:{group_2}0"]

    return [*work_hours, f"{group_1}:{group_2}0"]

def handle_has_hours_AM(hours: re.Match[str], work_hours: list[str]) -> list[str]:
    group_1: int = int(hours.group(1))

    if group_1 == 12:
        return [*work_hours, f"00:00"]

    elif group_1 <= 9:
        return [*work_hours, f"0{group_1}:00"]

    return [*work_hours, f"{group_1}:00"]

def handle_has_mins_PM(minutes: re.Match[str], work_hours: list[str]) -> list[str]:

    group_1: int = int(minutes.group(1))
    group_2: int = int(minutes.group(2))

    if group_1 > 12 or group_1 < 1:
        raise ValueError

    elif group_1 == 12:
        return [*work_hours, f"12:{group_2}0"]
    return [*work_hours, f"{group_1 + 12}:{group_2}0"]

def handle_has_hours_PM(hours: re.Match[str], work_hours: list[str]) -> list[str]:
    group_1: int = int(hours.group(1))

    if int(group_1) == 12:
        return [*work_hours, f"12:00"]
    return [*work_hours, f"{group_1 + 12}:00"]

def handle_AM(time: str, work_hours: list[str]) -> list[str]:

    if minutes := has_mins_regex(time):
        return handle_has_mins_AM(minutes, work_hours)

    elif hours := has_hours_regex(time):

        if int(time) > 12 or int(time) < 1:
            raise ValueError
        # // Else, handle the time
        return handle_has_hours_AM(hours)
    raise ValueError

def handle_PM(time: str, work_hours: list[str]) -> list[str]:

    if minutes := has_mins_regex(time):
        return handle_has_mins_PM(minutes, work_hours)

    elif hours := has_hours_regex(time):

        if int(time) > 12 or int(time) < 1:
            raise ValueError

        return handle_has_hours_PM(hours)
    raise ValueError

def convert(s: str) -> str:

    work_hours: list[str] = []

    work_times: list = find_work_times(s)

    if len(work_times) > 2 or len(work_times) < 2:
        raise ValueError

    for time in work_times:
        time: str = str(time).lower()

        if " am" in time:
            time: str = time.strip(" am")
            work_hours = handle_AM(time, work_hours)

        elif " pm" in time:
            time: str = time.strip(" pm")
            work_hours = handle_PM(time, work_hours)

    if len(work_hours) == 2:
        return f"{work_hours[0]} to {work_hours[1]}"
    raise ValueError

if __name__ == "__main__":
    main()
