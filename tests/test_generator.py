from src.core.password_generator import generate_password


def test_generator_length():
    password = generate_password(length=20)
    assert len(password) == 20


def test_generator_requires_pool():
    try:
        generate_password(use_upper=False, use_lower=False, use_digits=False, use_symbols=False)
        assert False
    except ValueError:
        assert True
