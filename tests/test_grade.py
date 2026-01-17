import pytest

from grade import get_grade

# def test_grade_A():
#     assert get_grade(95, 90, 93) == 'A'

# def test_grade_B():
#     assert get_grade(70, 70, 100) == 'B'

# def test_grade_C():
#     assert get_grade(70, 70, 70) == 'C'

# def test_grade_D():
#     assert get_grade(65, 70, 59) == 'D'

# def test_grade_F():
#     assert get_grade(44, 55, 52) == 'F'

@pytest.mark.parametrize(
    "s1, s2, s3, expected",
    [
        (95, 90, 93, 'A'),
        (85, 80, 82, 'B'),
        (75, 70, 72, 'C'),
        (65, 60, 62, 'D'),
        (50, 55, 58, 'F'),
    ]
)

def test_get_grade(s1, s2, s3, expected):
    assert get_grade(s1, s2, s3) == expected