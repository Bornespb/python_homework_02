from typing import TypeVar, assert_type

"""
TODO:

The function `add` accepts two arguments and returns a value, they all have the same type.
The type can only be str or int.
"""
T = TypeVar("T", int, str)


def add(a: T, b: T) -> T:
    return a


assert_type(add(1, 2), int)
assert_type(add("1", "2"), str)

add(["1"], ["2"])  # expect-type-error
add("1", 2)  # expect-type-error
