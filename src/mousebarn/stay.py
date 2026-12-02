import urllib.parse
from typing import TypedDict, List, Dict, Any, cast
from datetime import datetime

from .common import call_api, make_common_args, parse_date_columns, default_base_url
class Stay(TypedDict):
    """ 
    Records a mouse spending time in a nest box (entering then exiting) 
    """

    id  : int
    """ Unique identifier for the stay """

    entry_time : datetime
    """ Date and time of the mouse entered the box, in Zurich time """

    exit_time : datetime
    """ Date and time of the mouse exited the box, in Zurich time """

    time_in_secs : float
    """ number of seconds the mouse was in the box (difference between exit_time and entry_time) """

    transponder: str
    """ the hex string for the transponder """

    box : int
    """ the box number that the stay took place in """

    sex: str
    """ empty string, XX or XY """

    entry_id: int
    """ id of the corresponding mouse event table entry (see get_event) for the entry """

    exit_id: int
    """ id of the corresponding mouse event table entry (see get_event) for the exit """

    implicit: bool
    """ this was not a real reading but was created synthetically to make data consistent (eg due to missing antenna reading) """

def get_stays(
        apikey: str,
        from_date : str, 
        to_date: str, 
        box: int|List[int]|None=None, 
        transponder: str|List[str]|None=None, 
        date_range_on: str|None=None,
        order_by: str|None=None,
        skip: int|None=None,
        take: int|None=None,
        base_url: str=default_base_url,
        ) -> List[Stay]:
    """
    Get raw mouse readings between two dates.

    Args:
        apikey (str): The API key for accessing the database
        from_date (str): Fetch readings from this date (inclusive), format yyyy-mm-dd
        to_date (str): Fetch readings to this date (inclusive), format yyyy-mm-dd
        box (int|List[int]|None): If passed, only fetch readings for this box number or these box numbers
        transponder (str|List[str]|None): If passed, only fetch readings for this transponder or these transponders (eg 00-08-1c-2b-29)
        date_range_on (str|None): "entry" or "exit".  If "entry", the fron and to dates refer to entry time. Otherwise they refer to exit time. Default entry
        order_by (str|None): Order of returned rows. Either entry_time, exit_time, box,entry_time, box,exit_time or transponder,entry_time or transponder,exit_time. A - in front, eg box,-entry_time orders by that parameter in reverse. Default entry_time
        skip (int|None): Skip this number of rows. Usually used together with take.  Default 0.
        take (int|None): If greater than zero, only return at most this number of rows. Default 0 which means return all rows
        base_url (str): The base URL for calling the API (defaults to the mousebarn)

    Returns:
        List[Event]: Matching stays

    Raises:
        MousebarnFetchError: If the API call fails

    """

    from_date = urllib.parse.quote(from_date)
    to_date = urllib.parse.quote(to_date)
    params = make_common_args(
        box=box,
        transponder=transponder,
        date_range_on=date_range_on,
        order_by=order_by,
        skip=skip,
        take=take,
    )
    url = f"/v1/stays/{from_date}/{to_date}"
    if (len(params) > 0):
        url = url + "?" + params
    resp = call_api(apikey, url, base_url)
    parse_date_columns(cast(List[Dict[str,Any]], resp), ["entry_time", "exit_time"])

    return cast(List[Stay], resp)

def get_stay(
        apikey: str,
        stay_id: int,
        base_url: str=default_base_url,
        ) -> Stay:
    """
    Get a single mouse stay.  Raise an exception if it does 
    not exist.

    Args:
        apikey (str): The API key for accessing the database
        stay_id (int): The stay ID to fetch
        base_url (str): The base URL for calling the API (defaults to the mousebarn)

    Returns:
        Stay: The stay

    Raises:
        MousebarnFetchError: If the API call fails or the record does not exist

    """

    url = f"/v1/stay/{stay_id}"
    resp = call_api(apikey, url, base_url)
    parse_date_columns(cast(Dict[str,Any], resp), ["entry_time", "exit_time"])

    return cast(Stay, resp)

 