import urllib.parse
from typing import TypedDict, List, Dict, Any, cast
from datetime import datetime

from .common import call_api, make_common_args, parse_date_columns, default_base_url
class Event(TypedDict):
    """ 
    Reading at a single antenna 
    """

    id  : int
    """ Unique identifier for the event """

    event_time : datetime
    """ Date and time of the event in Zurich time """

    event_type : str
    """ Entry or exit """

    transponder: str
    """ the hex string for the transponder """

    box : int
    """ the box number that generated the reading """

    sex: str
    """ empty string, XX or XY """

    reading_id: int
    """ id of the corresponding reading table enty (see get_readings) """

    implicit: bool
    """ if true, this was not a real reading but was created synthetically to make data consistent (eg due to missing antenna reading) """

def get_events(
        apikey: str,
        from_date : str, 
        to_date: str, 
        box: int|List[int]|None=None, 
        transponder: str|List[str]|None=None, 
        order_by: str|None=None,
        skip: int|None=None,
        take: int|None=None,
        base_url: str=default_base_url,
        ) -> List[Event]:
    """
    Get raw mouse readings between two dates.

    Args:
        apikey (str): The API key for accessing the database
        from_date (str): Fetch readings from this date (inclusive), format yyyy-mm-dd
        to_date (str): Fetch readings to this date (inclusive), format yyyy-mm-dd
        box (int|List[int]|None): If passed, only fetch readings for this box number or these box numbers
        transponder (str|List[str]|None): If passed, only fetch readings for this transponder or these transponders (eg 00-08-1c-2b-29)
        unique (bool): If True, filter out duplicate readings (readings on same transponder, box and antenna within 5 seconds of each other)
        order_by (str|None): Order of returned rows. Either event_time, box,event_time or transponder,event_time. A - in front, eg box,-event_time orders by that parameter in reverse. Default event_time
        skip (int|None): Skip this number of rows. Usually used together with take.  Default 0.
        take (int|None): If greater than zero, only return at most this number of rows. Default 0 which means return all rows
        base_url (str): The base URL for calling the API (defaults to the mousebarn)

    Returns:
        List[Event]: Matching readings

    Raises:
        MousebarnFetchError: If the API call fails

    """

    from_date = urllib.parse.quote(from_date)
    to_date = urllib.parse.quote(to_date)
    params = make_common_args(
        box=box,
        transponder=transponder,
        order_by=order_by,
        skip=skip,
        take=take,
    )
    url = f"/v1/events/{from_date}/{to_date}"
    if (len(params) > 0):
        url = url + "?" + params
    resp = call_api(apikey, url, base_url)
    parse_date_columns(cast(List[Dict[str,Any]], resp), ["event_time"])

    return cast(List[Event], resp)

def get_event(
        apikey: str,
        event_id: int,
        base_url: str=default_base_url,
        ) -> Event:
    """
    Get a single mouse entry or exit event.  Raise an exception if it does 
    not exist.

    Args:
        apikey (str): The API key for accessing the database
        event_id (int): The event ID to fetch
        base_url (str): The base URL for calling the API (defaults to the mousebarn)

    Returns:
        Event: The event

    Raises:
        MousebarnFetchError: If the API call fails or the reading does not exist

    """

    url = f"/v1/event/{event_id}"
    resp = call_api(apikey, url, base_url)
    parse_date_columns(cast(Dict[str,Any], resp), ["event_time"])

    return cast(Event, resp)

 