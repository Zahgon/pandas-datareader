from datetime import datetime

from pandas_datareader.iex import IEX

# Data provided for free by IEX
# Data is furnished in compliance with the guidelines promulgated in the IEX
# API terms of service and manual
# See https://iextrading.com/api-exhibit-a/ for additional information
# and conditions of use


class Deep(IEX):
    """
    Retrieve order book data from IEX

    Notes
    -----
    Real-time depth of book quotations direct from IEX. Returns aggregated
    size of resting displayed orders at a price and side. Does not indicate
    the size or number of individual orders at any price level. Non-displayed
    orders and non-displayed portions of reserve orders are not counted.

    Also provides last trade price and size information. Routed executions
    are not reported.
    """

    def __init__(
        self,
        symbols=None,
        service=None,
        start=None,
        end=None,
        retry_count=3,
        pause=0.1,
        session=None,
    ):
        if isinstance(symbols, str):
            symbols = symbols.lower()
        else:
            symbols = [s.lower() for s in symbols]

        super().__init__(
            symbols=symbols,
            start=start,
            end=end,
            retry_count=retry_count,
            pause=pause,
            session=session,
        )
        self.sub = service

    @property
    def service(self):
        """Service endpoint"""
        pass

    def _read_lines(self, out):
        """
        IEX depth of book data varies and shouldn't always be returned in a DF

        Parameters
        ----------
        out: bytes
            The raw output from an HTTP request

        Returns
        -------
        DataFrame
        """

        # Runs appropriate output functions per the service being accessed.
        fmap = {
            "book": "_pass",
            "op-halt-status": "_convert_tstamp",
            "security-event": "_convert_tstamp",
            "ssr-status": "_convert_tstamp",
            "system-event": "_read_system_event",
            "trades": "_pass",
            "trade-breaks": "_convert_tstamp",
            "trading-status": "_read_trading_status",
            None: "_pass",
        }

        if self.sub in fmap:
            return getattr(self, fmap[self.sub])(out)
        else:
            raise ValueError(f"Invalid service specified: {self.sub}.")

    def _read_system_event(self, out):
        # Map the response code to a string output per the API docs.
        # Per: https://www.iextrading.com/developer/docs/#system-event-message
        pass

    @staticmethod
    def _pass(out):
        pass

    def _read_trading_status(self, out):
        # Reference: https://www.iextrading.com/developer/docs/#trading-status
        pass

    @staticmethod
    def _convert_tstamp(out):
        # Searches for top-level timestamp attributes or within dictionaries
        pass
