from hypothesis import given
from hypothesis import strategies as st


@given(st.integers(), st.integers())
def test_addition_is_comutative(a, b):
    assert a + b == b + a

# day3/tests/test_hypotesis.py::test_addition_is_comutative PASSED         [100%]