import urllib.parse
from typing import TypedDict, List, Dict, Any, cast
from datetime import datetime

from .common import call_api, make_common_args, parse_date_columns, default_base_url
class MouseActivity(TypedDict):
    """ 
    Records activity in a nest box on a per-mouse basis - entries, exits and meetings 
    """

    id  : int
    """ Unique identifier for the activity """

    event_time : datetime
    """ Date and time of the activity, in Zurich time """

    event_type : datetime
    """ either "entry", "exit", "partner entry" or "partner exit" """

    stay_time_in_secs : float
    """ amount of time the mouse stayed in the box """

    num_partners_after_event: int
    """ number of other mice in the box immediately after this event """

    meeting_time_in_secs: float
    """ length of time mouse stayed in the box with the partner mouse """

    event_length: float
    """ duration in seconds for this event """

    transponder: str
    """ the hex string for the transponder for mouse """

    partner_transponder: str
    """ trasnsponder of other mouse this one encourered in a box (or None if this activity is an entry or exit) """

    box : int
    """ the box number that the activity took place in """

    sex: str
    """ sex of mouse, blank, XX or XY """

    stay_id: int
    """ ID of the mouse's stay in the box (see get_stay) """

def get_mouseactivity(
        apikey: str,
        from_date : str, 
        to_date: str, 
        box: int|List[int]|None=None, 
        transponder: str|List[str]|None=None, 
        filter_partners: bool|None=None,
        skip: int|None=None,
        take: int|None=None,
        base_url: str=default_base_url,
        ) -> List[MouseActivity]:
    """
    Get activity in a nest box on a per-mouse basis - entries, exits and meetings

    Args:
        apikey (str): The API key for accessing the database
        from_date (str): Fetch readings from this date (inclusive), format yyyy-mm-dd
        to_date (str): Fetch readings to this date (inclusive), format yyyy-mm-dd
        box (int|List[int]|None): If passed, only fetch readings for this box number or these box numbers
        transponder (str|List[str]|None): If passed, only fetch readings for this transponder or these transponders (eg 00-08-1c-2b-29)
        filter_partners (bool|None): If t, also filter partner mice (the mice that a given mouse encountered in a box) by the transponder list). Default false
        skip (int|None): Skip this number of rows. Usually used together with take.  Default 0.
        take (int|None): If greater than zero, only return at most this number of rows. Default 0 which means return all rows
        base_url (str): The base URL for calling the API (defaults to the mousebarn)

    Returns:
        List[MouseActivity]: Matching activity

    Raises:
        MousebarnFetchError: If the API call fails

    """

    from_date = urllib.parse.quote(from_date)
    to_date = urllib.parse.quote(to_date)
    params = make_common_args(
        box=box,
        transponder=transponder,
        filter_partners=filter_partners,
        skip=skip,
        take=take,
    )
    url = f"/v1/mouseactivity/{from_date}/{to_date}?flat=t"
    if (len(params) > 0):
        url = url + "&" + params
    resp = call_api(apikey, url, base_url)
    parse_date_columns(cast(List[Dict[str,Any]], resp), ["event_time"])

    return cast(List[MouseActivity], resp)
