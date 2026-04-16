import os
import re

from pandas_datareader.base import _DailyBaseReader


class QuandlReader(_DailyBaseReader):
    """
    Returns DataFrame of historical stock prices from symbol, over date
    range, start to end.

    .. versionadded:: 0.5.0

    Parameters
    ----------
    symbols : string
        Possible formats:
        1. DB/SYM: The Quandl 'codes': DB is the database name,
        SYM is a ticker-symbol-like Quandl abbreviation
        for a particular security.
        2. SYM.CC: SYM is the same symbol and CC is an ISO country code,
        will try to map to the best single Quandl database for that country.
        Beware of ambiguous symbols (different securities per country)!
        Note: Cannot use more than a single string because of the inflexible
        way the URL is composed of url and _get_params in the superclass
    start : string, int, date, datetime, Timestamp
        Starting date. Parses many different kind of date
        representations (e.g., 'JAN-01-2010', '1/1/10', 'Jan, 1, 1980'). Defaults to
        20 years before current date.
    end : string, int, date, datetime, Timestamp
        Ending date
    retry_count : int, default 3
        Number of times to retry query request.
    pause : int, default 0.1
        Time, in seconds, to pause between consecutive queries of chunks. If
        single value given for symbol, represents the pause between retries.
    chunksize : int, default 25
        Number of symbols to download consecutively before initiating pause.
    session : Session, default None
        requests.sessions.Session instance to be used
    api_key : str, optional
        Quandl API key . If not provided the environmental variable
        QUANDL_API_KEY is read. The API key is *required*.
    """

    _BASE_URL = "https://www.quandl.com/api/v3/datasets/"

    def __init__(
        self,
        symbols,
        start=None,
        end=None,
        retry_count=3,
        pause=0.1,
        session=None,
        chunksize=25,
        api_key=None,
    ):
        super().__init__(symbols, start, end, retry_count, pause, session, chunksize)
        if api_key is None:
            api_key = os.getenv("QUANDL_API_KEY")
        if not api_key or not isinstance(api_key, str):
            raise ValueError(
                "The Quandl API key must be provided either "
                "through the api_key variable or through the "
                "environmental variable QUANDL_API_KEY."
            )
        self.api_key = api_key

    @property
    def url(self):
        """API URL"""
        pass

    def _fullmatch(self, regex, string, flags=0):
        """Emulate python-3.4 re.fullmatch()."""
        pass

    _COUNTRYCODE_TO_DATASET = dict(
        # https://www.quandl.com/data/EURONEXT-Euronext-Stock-Exchange
        BE="EURONEXT",
        # https://www.quandl.com/data/HKEX-Hong-Kong-Exchange
        CN="HKEX",
        # https://www.quandl.com/data/SSE-Boerse-Stuttgart
        DE="SSE",
        FR="EURONEXT",
        # https://www.quandl.com/data/NSE-National-Stock-Exchange-of-India
        IN="NSE",
        # https://www.quandl.com/data/TSE-Tokyo-Stock-Exchange
        JP="TSE",
        NL="EURONEXT",
        PT="EURONEXT",
        # https://www.quandl.com/data/LSE-London-Stock-Exchange
        UK="LSE",
        # https://www.quandl.com/data/WIKI-Wiki-EOD-Stock-Prices
        US="WIKI",
    )

    def _db_from_countrycode(self, code):
        pass

    def _get_params(self, symbol):
        return {}

    def read(self):
        """Read data"""
        df = super().read()
        df.rename(
            columns=lambda n: n.replace(" ", "")
            .replace(".", "")
            .replace("/", "")
            .replace("%", "")
            .replace("(", "")
            .replace(")", "")
            .replace("'", "")
            .replace("-", ""),
            inplace=True,
        )
        return df
