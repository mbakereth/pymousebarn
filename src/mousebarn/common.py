from typing import Dict, Any, List
import requests
import gzip
import json
import urllib.parse
import datetime

from .exception import MousebarnFetchError, MousebarnFetchErrorCode

default_base_url = "https://ieu-clom.bioc.uzh.ch/api"

def call_api(apikey: str, url: str, base_url: str=default_base_url) -> Dict[str, Any]|List[Dict[str,Any]]:

    url = base_url + url

    headers = {
        "Authorization": "ApiKey " + apikey,
        "Accept-Encoding": "gzip",
    }

    try:

        response = requests.get(url, headers=headers)
        if (response.status_code == 404):
            raise MousebarnFetchError(MousebarnFetchErrorCode.SERVER_ERROR, 
                f"{url} not found")

        # requests transparently decompresses bodies sent with "Content-Encoding: gzip".
        # Some servers instead send a gzip file as the body (e.g. Content-Type: application/gzip)
        # without that header, so detect the gzip magic bytes and decompress manually.
        body = response.content
        if body[:2] == b"\x1f\x8b":
            try:
                body = gzip.decompress(body)
            except (OSError, EOFError):
                raise MousebarnFetchError(MousebarnFetchErrorCode.FORMAT_ERROR, 
                    "Could not decompress gzipped response")

        try:
            data : Dict[str,Any] = json.loads(body) if body else {}
        except (ValueError, UnicodeDecodeError):
            data = {}

        if (response.status_code == 401):
            print("HERE")
            raise MousebarnFetchError(MousebarnFetchErrorCode.ACCESS_DENIED, 
                f"{response.status_code}: {data["error_description"]}" if "error_description" in data else "f{response.status_code}: Access denied")
        elif (response.status_code != 200):
            raise MousebarnFetchError(MousebarnFetchErrorCode.SERVER_ERROR, 
                f"{response.status_code}: {data["error_description"]}" if "error_description" in data else f"{response.status_code}: Server error")

        return data

    except Exception as e:
        raise MousebarnFetchError(MousebarnFetchErrorCode.SERVER_ERROR, str(e))

def make_common_args(
        box: int|List[int]|None=None,
        transponder: str|List[str]|None=None,
        take: int|None=None,
        skip: int|None=None,
        order_by: str|None=None,
        unique: bool|None=None,
        filter_partners: bool|None=None,
        date_range_on: str|None=None,
        transponder_list_for: str|None=None
        ) -> str:
    """
    Make a URL-encoded string from the passed parameters.

    Args:
        transponder (str|List[str]|None): A transponder (eg 00-08-2e-a3-ac) or a vector of transponders.  Default None
        box (int|List[int]|None): A box (eg 40) or a vector of boxes.  Default None
        unique (bool|None): Whether to return unique rows (not applicable to all endpoints).  True, False or None. Default None
        date_range_on (str|None):  for some endpoints, this can be passed as entry or exit. Default None
        transponder_list_for (str|None): for meetings, either None, both or either.
        skip (int|None): if given, skip this number of rows from the start.  Can be used together with take
        take (int|None): if given, only return this number of rows.  Can be used  together with skip.
        order_by (str|None): What to sort results by. either event_time,box or event_time. Default event_time
        filter_partners (bool|None): for mouseactivity. If True, also filter partner mice.

    Returns:
        str: a string that can be appended after the ? in a URL

    """

    params: Dict[str,str] = {}
    if (box is not None):
        if (type(box) == int):
            params["box"] = str(box)
        elif (type(box) == list):
            params["box"] = ",".join(str(x) for x in box)
    if (transponder is not None):
        if (type(transponder) == str):
            params["transponder"] = transponder
        elif (type(transponder) == list):
            params["transponder"] = ",".join(transponder)
    if (unique is not None):
        params["unique"] = "t" if unique else "f"
    if (take is not None):
        params["take"] = str(take)
    if (skip is not None):
        params["skip"] = str(skip)
    if (order_by is not None):
        params["order_by"] = order_by
    if (date_range_on is not None):
        params["date_range_on"] = date_range_on
    if (transponder_list_for is not None):
        params["transponder_list_for"] = transponder_list_for
    if (filter_partners is not None):
        params["filter_partners"] = "t" if filter_partners else "f"


    return urllib.parse.urlencode(params)

def parse_date_columns(data: List[Dict[str, Any]]|Dict[str, Any], data_column_names: List[str]):
  if (type(data) == list):
    for row in data:
        for field in data_column_names:
            row[field] = datetime.datetime.fromisoformat(row[field])
  elif (type(data) == dict):
    for field in data_column_names:
        data[field] = datetime.datetime.fromisoformat(data[field])
