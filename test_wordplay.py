import wordplay

def test_nested_sum():
    assert wordplay.nested_sum([[1, 3, 5], [2, 4, 6]]) == 21
    assert wordplay.nested_sum([[3, 7], [5, 2, 3], [1, 9, 0]]) == 30


def test_cumulative_sum():
    assert wordplay.cumulative_sum([1, 2, 3, 4]) == [1, 3, 6, 10]
    assert wordplay.cumulative_sum([1, 2, 4, 3]) == [1, 3, 7, 10]
    assert wordplay.cumulative_sum([5, 3, 8, 2]) == [5, 8, 16, 18]
