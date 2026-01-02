# content of test_sample.py
# def inc(x):
#     return x + 1


# def test_answer():
#     assert inc(3) == 4







# import pytest
# import numpy as np
# def test_floats():
#     assert (0.1+0.2) == pytest.approx(0.4)

# def test_arrays():
#     a = np.array([1.0, 2.0, 3.0])
#     b = np.array([0.9999, 2.0001, 3.0])
#     assert a == pytest.approx(b)







# import pytest

# def test_zero_division():
#     with pytest.raises(ZeroDivisionError):
#         1 / 0







# import pytest
# def test_recursion_depth():
#     with pytest.raises(RuntimeError) as excinfo:

#         def f():
#             f()

#         f()
#     assert "maximum recursion" in str(excinfo.value)












# content of test_class.py
import pytest
class TestClass:
    def test_one(self):
        x = "this"
        assert "h" in x

    def test_two(self):
        x = "hello"
        assert hasattr(x, "check")

