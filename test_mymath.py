import mymath
#from mymath import add
import pytest



@pytest.mark.parametrize("x,y,expected_result", [
    (2, 3, 5),
    (2, 2, 4),
    (-1, 1, 0),
])
def test_add(x, y, expected_result):
    assert mymath.add(x, y) == expected_result

@pytest.mark.xfail(reason = "management told us not to fix it now - issue #42")
def test_multiply_2_3():
    assert mymath.multiply(2, 3) == 6

def test_multiply():
    assert mymath.multiply(2, 2) == 4

def test_factorial():
    assert mymath.factorial(2) == 2

def test_factorial_negative_number():
    with pytest.raises(Exception) as err:
        mymath.factorial(-1)

    assert err.type == ValueError
    assert str(err.value) == "factorial needs a positive integer. -1 was given"


# def test_add_2_3():
#     assert mymath.add(2, 3) == 5


# def test_add_2_2():
#     assert mymath.add(2, 2) == 4

    # if not mymath.add(2, 3) == 5:
    #     raise Exception(...)

