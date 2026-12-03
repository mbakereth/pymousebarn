Mousebarn API Python Adapter
============================

This package provides function to fetch data from the University of Zurich
mousebarn into dataframes in R.

The mousebarn itself is a database running as an external service,  It is
accessible only with an account and API key.  For this, please contact the
team at the University of Zurich.

Getting Access
--------------

You will need an account with which to create your own API key to access the
database.  Contact the mousebarn application administrator at UZH to get an account.
One you have the account, 

1. Go to ``https://ieu-clom.bioc.uzh.ch/api``
2. Log in
3. Click on *Manage your account*
4. Click on *Manage your API keys*
5. Click on *Create key*
6. Enter a name and press *Create Key*
7. Copy the key to the clipboard, which you can do by clicking on the copy button to the right of it.

Make sure you save the key somewhere.  If you forget it, you will have to create a new one.  The key
will expire after one year, after which you will have to make a new one.

Example Usage
-------------

Install from Pypi:

.. code-block:: bash

   pip install mousebarn

Usage:

.. code-block:: python

   from mousebarn import get_meetings

   apikey = "<API key you got from above>"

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

Switching Database
------------------

By default, the function connect to the Mousebarn database at ``https://ieu-clom.bioc.uzh.ch/api``.  
You can use the Irchelbarn database, ``https://ieu-clom.bioc.uzh.ch/irchelbarn/api``, instead
by passing it in the variable ``base_url``, eg

.. code-block:: python

   from mousebarn import get_meetings

   apikey = "<API key you got from above>"

   # obtain all meetings between mice from 27 to 28 Feb 2025 inclusive
   meetings = get_meetings(apikey, "2025-02-27", "2025-02-28", base_url="https://ieu-clom.bioc.uzh.ch/irchelbarn/api")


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
* ``get_meetings``
* ``get_boxactivity``
* ``get_mouseactivity``

Using Pandas
------------

The functions ``get_readings``, ``get_events``, ``get_stays``, ``get_meetings``,
``get_meetings``, ``get_mouseactivity`` and ``get_boxactivity`` all create 
output that is compatible with Pandas, for example:

.. code-block:: python

   from mousebarn import get_meetings
   import pandas

   # only return meetings that occurred in box 40
   meetings = get_meetings(apikey, "2025-02-27", "2025-02-28", box = 40)

   df = pandas.DataFrame(meetings)

Getting Help
------------

Within Python, you can use ``help()`` on any of the above functions. eg

.. code-block:: python

   from mousebarn import *
   help(get_meetings)

Full API documentation is at https://pymousebarn.readthedocs.io/en/latest/

Author
------

Matthew Baker
