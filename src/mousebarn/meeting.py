import urllib.parse
from typing import TypedDict, List, Dict, Any, cast
from datetime import datetime

from .common import call_api, make_common_args, parse_date_columns, default_base_url
class Meeting(TypedDict):
    """ 
    Records a mouse meeting another mouse in a nest box 
    """

    id  : int
    """ Unique identifier for the meeting """

    overlap_start_time : datetime
    """ Date and time both mice started to be in the box, in Zurich time """

    overlap_end_time : datetime
    """ Date and time of both mice ceased to be in the box, in Zurich time """

    time_in_secs : float
    """ Number of seconds both mice were in the box """

    transponder1: str
    """ the hex string for the transponder for first mouse """

    transponder2: str
    """ the hex string for the transponder for second mouse """

    box : int
    """ the box number that the meeting took place in """

    sex1: str
    """ sex of mouse 1, blank, XX or XY """

    sex2: str
    """ sex of mouse2, blank, XX or XY """

    stay1_id: int
    """ ID of mouse 1's stay in the box (see get_stay) """

    stay2_id: int
    """ ID of mouse 2's stay in the box (see get_stay) """

def get_meetings(
        apikey: str,
        from_date : str, 
        to_date: str, 
        box: int|List[int]|None=None, 
        transponder: str|List[str]|None=None, 
        date_range_on: str|None=None,
        transponder_list_for: str|None=None,
        order_by: str|None=None,
        skip: int|None=None,
        take: int|None=None,
        base_url: str=default_base_url,
        ) -> List[Meeting]:
    """
    Get meetings between two mice in a nest box.

    Args:
        apikey (str): The API key for accessing the database
        from_date (str): Fetch readings from this date (inclusive), format yyyy-mm-dd
        to_date (str): Fetch readings to this date (inclusive), format yyyy-mm-dd
        box (int|List[int]|None): If passed, only fetch readings for this box number or these box numbers
        transponder (str|List[str]|None): If passed, only fetch readings for this transponder or these transponders (eg 00-08-1c-2b-29)
        transponder_list_for (str|None): "either" or "both".  If value is "either" and transponders is given, return meetings where either mouse is in the list. If value is both, return values where both mice are in the list. Default "either"
        date_range_on (str|None): "start" or "end".  If "start", the fron and to dates refer to overlap start time. Otherwise they refer to overlap end time. Default start
        order_by (str|None): Order of returned rows. Either overlap_start_time or overlap_end_time or box,overlap_start_time or box,overlap_end_time or transponder,overlap_start_time or transponder,overlap_end_time. A - in front, eg box,-event_time orders in reverse. Default overlap_start_time
        skip (int|None): Skip this number of rows. Usually used together with take.  Default 0.
        take (int|None): If greater than zero, only return at most this number of rows. Default 0 which means return all rows
        base_url (str): The base URL for calling the API (defaults to the mousebarn)

    Returns:
        List[Event]: Matching meetings

    Raises:
        MousebarnFetchError: If the API call fails

    """

    from_date = urllib.parse.quote(from_date)
    to_date = urllib.parse.quote(to_date)
    params = make_common_args(
        box=box,
        transponder=transponder,
        date_range_on=date_range_on,
        transponder_list_for=transponder_list_for,
        order_by=order_by,
        skip=skip,
        take=take,
    )
    url = f"/v1/meetings/{from_date}/{to_date}"
    if (len(params) > 0):
        url = url + "?" + params
    resp = call_api(apikey, url, base_url)
    parse_date_columns(cast(List[Dict[str,Any]], resp), ["overlap_start_time", "overlap_end_time"])

    return cast(List[Meeting], resp)

def get_meeting(
        apikey: str,
        meeting_id: int,
        base_url: str=default_base_url,
        ) -> Meeting:
    """
    Get a single mouse meeting. Raise an exception if it is not found.

    Args:
        apikey (str): The API key for accessing the database
        meeting_id (int): The meeting ID to fetch
        base_url (str): The base URL for calling the API (defaults to the mousebarn)

    Returns:
        Meeting: The meeting

    Raises:
        MousebarnFetchError: If the API call fails or the record does not exist

    """

    url = f"/v1/meeting/{meeting_id}"
    resp = call_api(apikey, url, base_url)
    parse_date_columns(cast(Dict[str,Any], resp), ["overlap_start_time", "overlap_end_time"])

    return cast(Meeting, resp)

 