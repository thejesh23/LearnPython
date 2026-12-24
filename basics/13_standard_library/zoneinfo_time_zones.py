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


def main() -> None:
    zone_basics_demo()


if __name__ == "__main__":
    main()
