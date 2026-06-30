from src.main import validate_input, calculate_simple_interest

def test_validate_input():
    with pytest.raises(ValueError):
        validate_input(0, 10)
    with pytest.raises(ValueError):
        validate_input(100001, 10)
    with pytest.raises(ValueError):
        validate_input(100, -1)
    with pytest.raises(ValueError):
        validate_input(100, 21)
    validate_input(100, 10)

def test_calculate_simple_interest():
    assert calculate_simple_interest(1000, 10) == 100
    assert calculate_simple_interest(5000, 5, 2) == 500