from typing import Final

"""
TODO:

Make sure `my_list` cannot be re-assigned to.
"""


my_list: Final[list[int]] = []


my_list.append(1)
my_list = []
my_list = "something else"  # expect-type-error
