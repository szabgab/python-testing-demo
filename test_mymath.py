import mymath
import pytest

@pytest.mark.parametrize("x,y,expected_result", [
    (2, 3, 5),
    (2, 2, 4),
    (-1, 1, 0),
])
def test_add(x, y, expected_result):
    assert mymath.add(x, y) == expected_result


# def test_add_2_3():
#     assert mymath.add(2, 3) == 5


# def test_add_2_2():
#     assert mymath.add(2, 2) == 4

    # if not mymath.add(2, 3) == 5:
    #     raise Exception(...)

