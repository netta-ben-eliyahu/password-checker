from checker import check_strength


def test_strong_password():
    result = check_strength("Secure@123")
    assert result["message"] == "weak password"


def test_weak_password():
    result = check_strength("abc")
    assert result["message"] == "weak password"



def test_missing_uppercase():
    result = check_strength("secure@123")
    assert "Password should contain at least one uppercase letter." in result["suggestions"]


def test_missing_special_char():
    result = check_strength("Secure123")
    assert "Password should contain at least one special character." in result["suggestions"]


def test_missing_number():
    result = check_strength("Secure@abc")
    assert "Password should contain at least one digit." in result["suggestions"]


def test_strong_password():
    result = check_strength("Monkey@Sky9")
    assert result["message"] == "good password"

def test_common_word():
    # should fail because contains "password"
    result = check_strength("MyPassword123!")
    assert "Password should not contain common words." in result["suggestions"]

def test_repeated_chars():
    result = check_strength("Hellooo@Sky9")
    assert "Password should not contain repeated characters." in result["suggestions"]

def test_date_pattern():
    result = check_strength("Monkey@2023-01-01")
    assert "Password should not contain date patterns." in result["suggestions"]

def test_short_password():
    # should fail because less than 8 characters
    result = check_strength("Short1!")
    assert "Password should be at least 8 characters long." in result["suggestions"]
