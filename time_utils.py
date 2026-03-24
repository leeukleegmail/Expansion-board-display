import time


def is_leap_year(year):
    return year % 4 == 0 and (year % 100 != 0 or year % 400 == 0)


def days_in_month(year, month):
    month_days = (31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31)
    if month == 2 and is_leap_year(year):
        return 29
    return month_days[month - 1]


def weekday_monday0(year, month, day):
    # Sakamoto's algorithm gives Sunday=0; convert to Monday=0.
    t = (0, 3, 2, 5, 0, 3, 5, 1, 4, 6, 2, 4)
    y = year - 1 if month < 3 else year
    weekday_sunday0 = (y + y // 4 - y // 100 + y // 400 + t[month - 1] + day) % 7
    return (weekday_sunday0 - 1) % 7


def last_sunday_of_month(year, month):
    last_day = days_in_month(year, month)
    weekday_last_day = weekday_monday0(year, month, last_day)
    days_back = (weekday_last_day + 1) % 7
    return last_day - days_back


def is_amsterdam_dst_utc(year, month, day, hour):
    # EU DST: starts last Sunday of March at 01:00 UTC, ends last Sunday of October at 01:00 UTC.
    if month < 3 or month > 10:
        return False
    if 3 < month < 10:
        return True
    if month == 3:
        switch_day = last_sunday_of_month(year, 3)
        if day > switch_day:
            return True
        if day < switch_day:
            return False
        return hour >= 1

    switch_day = last_sunday_of_month(year, 10)
    if day < switch_day:
        return True
    if day > switch_day:
        return False
    return hour < 1


def amsterdam_localtime_from_utc(utc_time, std_offset_hours):
    year, month, day, hour, minute, second, _, _ = utc_time
    dst_hours = 1 if is_amsterdam_dst_utc(year, month, day, hour) else 0
    offset_hours = std_offset_hours + dst_hours

    epoch_utc = time.mktime((year, month, day, hour, minute, second, 0, 0))
    return time.localtime(epoch_utc + (offset_hours * 3600))


def apply_minute_correction(dt, correction_minutes):
    if not correction_minutes:
        return dt

    year, month, day, hour, minute, second, _, _ = dt
    epoch = time.mktime((year, month, day, hour, minute, second, 0, 0))
    return time.localtime(epoch + (correction_minutes * 60))


def amsterdam_time_now(time_source_mode, time_source_utc_offset_hours, amsterdam_std_offset_hours, correction_minutes=0):
    source_time = time.localtime()

    if time_source_mode == "amsterdam":
        return apply_minute_correction(source_time, correction_minutes)

    if time_source_mode == "utc":
        ams_time = amsterdam_localtime_from_utc(source_time, amsterdam_std_offset_hours)
        return apply_minute_correction(ams_time, correction_minutes)

    year, month, day, hour, minute, second, _, _ = source_time
    source_epoch = time.mktime((year, month, day, hour, minute, second, 0, 0))
    utc_epoch = source_epoch - (time_source_utc_offset_hours * 3600)
    utc_time = time.localtime(utc_epoch)
    ams_time = amsterdam_localtime_from_utc(utc_time, amsterdam_std_offset_hours)
    return apply_minute_correction(ams_time, correction_minutes)
