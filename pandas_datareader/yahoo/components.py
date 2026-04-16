from pandas import DataFrame
from pandas.io.common import urlopen

from pandas_datareader.exceptions import DEP_ERROR_MSG, ImmediateDeprecationError

_URL = "http://download.finance.yahoo.com/d/quotes.csv?"


def _get_data(idx_sym):  # pragma: no cover
    """
    Returns DataFrame containing list of component information for
    index represented in idx_sym from yahoo. Includes component symbol
    (ticker), exchange, and name.

    Parameters
    ----------
    idx_sym : str
        Stock index symbol
        Examples:
        '^DJI' (Dow Jones Industrial Average)
        '^NYA' (NYSE Composite)
        '^IXIC' (NASDAQ Composite)

        See: http://finance.yahoo.com/indices for other index symbols

    Returns
    -------
    idx_df : DataFrame
    """
    pass
