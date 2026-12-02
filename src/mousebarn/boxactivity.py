import urllib.parse
from typing import TypedDict, List, Dict, Any, cast
from datetime import datetime

from .common import call_api, make_common_args, parse_date_columns, default_base_url
class BoxActivity(TypedDict):
    """ 
    Records activity in a nest box on a per-box basis - entries and exits 
    """

    id  : int
    """ Unique identifier for the activity """

    event_time : datetime
    """ Date and time of the activity, in Zurich time """

    event_type : datetime
    """ either "entry", "exit", "partner entry" or "partner exit" """

    stay_time_in_secs : float
    """ amount of time the mouse stayed in the box """

    event_length: float
    """ duration in seconds for this event """

    transponder: str
    """ the hex string for the transponder for mouse """

    box : int
    """ the box number that the activity took place in """

    sex: str
    """ sex of mouse, blank, XX or XY """

    stay_id: int
    """ ID of the mouse's stay in the box (see get_stay) """

def get_boxactivity(
        apikey: str,
        from_date : str, 
        to_date: str, 
        box: int|List[int]|None=None, 
        transponder: str|List[str]|None=None, 
        skip: int|None=None,
        take: int|None=None,
        base_url: str=default_base_url,
        ) -> List[BoxActivity]:
    """
    Get activity in a nest box on a per-box basis - entries and exits

    Args:
        apikey (str): The API key for accessing the database
        from_date (str): Fetch readings from this date (inclusive), format yyyy-mm-dd
        to_date (str): Fetch readings to this date (inclusive), format yyyy-mm-dd
        box (int|List[int]|None): If passed, only fetch readings for this box number or these box numbers
        transponder (str|List[str]|None): If passed, only fetch readings for this transponder or these transponders (eg 00-08-1c-2b-29)
        skip (int|None): Skip this number of rows. Usually used together with take.  Default 0.
        take (int|None): If greater than zero, only return at most this number of rows. Default 0 which means return all rows
        base_url (str): The base URL for calling the API (defaults to the mousebarn)

    Returns:
        List[BoxActivity]: Matching activity

    Raises:
        MousebarnFetchError: If the API call fails

    """

    from_date = urllib.parse.quote(from_date)
    to_date = urllib.parse.quote(to_date)
    params = make_common_args(
        box=box,
        transponder=transponder,
        skip=skip,
        take=take,
    )
    url = f"/v1/boxactivity/{from_date}/{to_date}?flat=t"
    if (len(params) > 0):
        url = url + "&" + params
    resp = call_api(apikey, url, base_url)
    parse_date_columns(cast(List[Dict[str,Any]], resp), ["event_time"])

    return cast(List[BoxActivity], resp)
