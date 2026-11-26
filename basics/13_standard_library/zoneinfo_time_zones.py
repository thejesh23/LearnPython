"""`zoneinfo` — real time zones, with daylight saving time handled for you.

    ZoneInfo("Europe/London")   a named zone from the IANA time zone database
    dt.astimezone(zone)         the same moment, shown in another zone

Store moments in UTC; convert to a local zone only to show them to people.
Some systems lack the zone database (pip install tzdata fixes that); this file
then falls back to fixed offsets so it still runs.
"""


from datetime import datetime, timedelta, timezone, tzinfo
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


FALLBACK_HOURS = {"Europe/London": 0, "America/New_York": -5, "Asia/Tokyo": 9}


def get_zone(name: str) -> tzinfo:
    """Return a ZoneInfo, or a fixed-offset stand-in if the data is missing."""
    try:
        return ZoneInfo(name)
    except ZoneInfoNotFoundError:
        print(f"  (note: no zone data for {name}; using a fixed offset)")
        return timezone(timedelta(hours=FALLBACK_HOURS[name]), name)


def zone_basics_demo() -> None:
    tokyo = get_zone("Asia/Tokyo")
    meeting = datetime(2024, 6, 1, 9, 0, tzinfo=tokyo)
    print(f"meeting in Tokyo: {meeting.isoformat()}")
    print(f"utcoffset: {meeting.utcoffset()}, tzname: {meeting.tzname()}")


def converting_demo() -> None:
    # One moment, three wall clocks.
    moment = datetime(2024, 6, 1, 12, 0, tzinfo=timezone.utc)
    for name in ["Europe/London", "America/New_York", "Asia/Tokyo"]:
        local = moment.astimezone(get_zone(name))
        print(f"{name:17} {local:%Y-%m-%d %H:%M} ({local.utcoffset()})")
    back = moment.astimezone(get_zone("Asia/Tokyo")).astimezone(timezone.utc)
    print(f"converted back to UTC, still equal? {back == moment}")


def dst_demo() -> None:
    london = get_zone("Europe/London")
    if not isinstance(london, ZoneInfo):
        print("fixed offsets have no daylight saving; skipping this part")
        return
    # Clocks went forward at 01:00 on 31 March 2024: 01:30 never happened.
    # Adding wall-clock time across the gap is safest done in UTC.
    before = datetime(2024, 3, 31, 0, 30, tzinfo=london)
    later = (before.astimezone(timezone.utc) + timedelta(hours=1)).astimezone(london)
    print(f"{before:%H:%M %Z} + 1 real hour = {later:%H:%M %Z}")

    # Clocks went back at 02:00 on 27 October 2024: 01:30 happened twice.
    # fold=0 means the first time, fold=1 the second.
    first = datetime(2024, 10, 27, 1, 30, tzinfo=london)
    second = first.replace(fold=1)
    print(f"01:30 fold=0 is {first.tzname()}, fold=1 is {second.tzname()}")


def store_utc_demo() -> None:
    # Store UTC; it never jumps for daylight saving, so sorting and
    # subtracting just work. Convert to a viewer's zone only at the end.
    saved = datetime(2024, 10, 27, 0, 15, tzinfo=timezone.utc).isoformat()
    print(f"stored: {saved}")
    loaded = datetime.fromisoformat(saved)
    shown = loaded.astimezone(get_zone("America/New_York"))
    print(f"shown to a New York user: {shown:%d %b %H:%M}")


def main() -> None:
    zone_basics_demo()
    print()
    converting_demo()
    print()
    dst_demo()
    print()
    store_utc_demo()


if __name__ == "__main__":
    main()
