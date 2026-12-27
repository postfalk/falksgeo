"""
Helpers to display action and progress
"""

import sys
from functools import wraps


class PercentDisplay(object):
    """
    Display progress in a loop.

    Pass count for inputs without a length, e.g. PercentDisplay(rows, count=20).
    The caller iterates over rows and calls inc() after each item. An explicit
    count takes precedence over len(collection) and never consumes the input.
    """

    def __init__(self, collection, count=None, percent_step=1, limit=None):
        if count is None:
            try:
                count = len(collection)
            except TypeError as exc:
                raise TypeError('Provide count for inputs without a length') from exc
        self.count = count
        self.brk = int(self.count/100*percent_step) + 1
        self.counter = 0
        self.limit = limit
        self.display()

    def display(self):
        percent = int(self.counter / self.count * 100) if self.count else 100
        sys.stdout.write(f'{percent}%\r')
        sys.stdout.flush()

    def check_debug(self):
        if self.limit and self.limit < self.counter:
            raise StopIteration

    def inc(self):
        self.counter += 1
        self.check_debug()
        if not self.counter % self.brk:
            self.display()


def print_docstring(f, *args, **kwargs):
    """
    Decorator: print the doc string of a function before execution
    """
    @wraps(f)
    def decorated(*args, **kwargs):
        snippet = f.__doc__.strip() if f.__doc__ else f.__name__
        print('\n', snippet, '\n', sep='')
        return f(*args, **kwargs)
    return decorated
