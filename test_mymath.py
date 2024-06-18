import mymath

def test_add():
    assert mymath.add(2, 3) == 5


def test_add_2_2():
    assert mymath.add(2, 2) == 4

    # if not mymath.add(2, 3) == 5:
    #     raise Exception(...)

