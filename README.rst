Mousebarn API Python Adapter
============================

This package provides function to fetch data from the University of Zurich
mousebarn into dataframes in R.

The mousebarn itself is a database running as an external service,  It is
accessible only with an account and API key.  For this, please contact the
team at the University of Zurich.

Example Usage
-------------

Install from Pypi:

.. code-block:: bash

   pip install mousebarn

Usage:

.. code-block:: python

   from mousebarn import get_meetings

   apikey = "<My API key for the database>"

   # obtain all meetings between mice from 27 to 28 Feb 2025 inclusive
   meetings = get_meetings(apikey, "2025-02-27", "2025-02-28")

Filtering
---------

Fetches can be filtered by box number and/or transponder, for example

.. code-block:: python

   # only return meetings that occurred in box 40
   meetings = get_meetings(apikey, "2025-02-27", "2025-02-28", box = 40)

   # only return meetings that occurred in boxes 40 or 44
   meetings = get_meetings(apikey, "2025-02-27", "2025-02-28", box = [40, 44])

List of Fuctions
----------------

The following functions are provided.

* ``get_readings``
* ``get_reading``
* ``get_events``
* ``get_event``
* ``get_stays``
* ``get_stay``
* ``get_meetings``
* ``get_meeting``
* ``get_mouseactivity``
* ``get_boxactivity``

Author
------

Matthew Baker
