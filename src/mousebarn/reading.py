import urllib.parse
from typing import TypedDict, List, Dict, Any, cast
from datetime import datetime

from .common import call_api, make_common_args, parse_date_columns, default_base_url
class Reading(TypedDict):
    """ 
    Reading at a single antenna 
    """

    id  : int
    """ Unique identifier for the reading """

    event_time : datetime
    """ Date and time of the reading in Zurich time """

    antenna : str
    """ outer or inner """

    transponder: str
    """ the hex string for the transponder """

    box : int
    """ the box number that generated the reading """

    sex: str
    """ empty string, XX or XY """

def get_readings(
        apikey: str,
        from_date : str, 
        to_date: str, 
        box: int|List[int]|None=None, 
        transponder: str|List[str]|None=None, 
        unique: bool=False,
        order_by: str|None=None,
        skip: int|None=None,
        take: int|None=None,
        base_url: str=default_base_url,
        ) -> List[Reading]:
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
        List[Reading]: Matching readings

    Raises:
        MousebarnFetchError: If the API call fails

    """

    from_date = urllib.parse.quote(from_date)
    to_date = urllib.parse.quote(to_date)
    params = make_common_args(
        box=box,
        transponder=transponder,
        unique=unique,
        order_by=order_by,
        skip=skip,
        take=take,
    )
    url = f"/v1/readings/{from_date}/{to_date}"
    if (len(params) > 0):
        url = url + "?" + params
    resp = call_api(apikey, url, base_url)
    parse_date_columns(cast(List[Dict[str,Any]], resp), ["event_time"])

    return cast(List[Reading], resp)

def get_reading(
        apikey: str,
        reading_id: int,
        base_url: str=default_base_url,
        ) -> Reading:
    """
    Get a single mouse reading.  Raise an exception if it does not exist.

    Args:
        apikey (str): The API key for accessing the database
        reading_id (int): The reading ID to fetch
        base_url (str): The base URL for calling the API (defaults to the mousebarn)

    Returns:
        Reading: The reading

    Raises:
        MousebarnFetchError: If the API call fails or the reading does not exist

    """

    url = f"/v1/reading/{reading_id}"
    resp = call_api(apikey, url, base_url)
    parse_date_columns(cast(Dict[str,Any], resp), ["event_time"])

    return cast(Reading, resp)

 