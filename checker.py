import re

def check_strength(password: str) -> dict:
    suggestions = []
    score = 0
    if length_check(password, suggestions):
        score += 1
    if uppercase_check(password, suggestions):
        score += 1
    if lowercase_check(password, suggestions):
        score += 1
    if special_char_check(password, suggestions):
        score += 1
    if digit_check(password, suggestions):
        score += 1
    if date_pattern_check(password, suggestions):
        score += 1
    if common_password_check(password, suggestions):
        score += 1

    if score==7:
        return {"message": "good password", "suggestions": suggestions}
    else:
        return {"message": "weak password", "suggestions": suggestions} 


def length_check(password: str,suggestions: list) -> bool:
    if len(password) < 8:
        suggestions.append("Password should be at least 8 characters long.")
        return False
    return True

def uppercase_check(password: str, suggestions: list) -> bool:
    if not any(char.isupper() for char in password):
        suggestions.append("Password should contain at least one uppercase letter.")
        return False
    return True

def lowercase_check(password: str, suggestions: list) -> bool:
    if not any(char.islower() for char in password):
        suggestions.append("Password should contain at least one lowercase letter.")
        return False
    return True

def special_char_check(password:str, suggestions: list) -> bool:
    if not any(char in "±!@#$%^&*()_+{}[];:/\|?<>,.`~§±" for char in password):
        suggestions.append("Password should contain at least one special character.")
        return False
    return True

def digit_check(password: str, suggestions: list) -> bool:
    if not any (char.isdigit() for char in password):
        suggestions.append("Password should contain at least one digit.")
        return False
    return True


def date_pattern_check(password: str, suggestions: list) -> bool:
    date_pattern = r"(\b\d{4}[-/]\d{2}[-/]\d{2}\b|\b\d{8}\b)"
    if re.search(date_pattern, password):
        suggestions.append("Password should not contain date patterns.")
        return False
    return True

def common_password_check(password: str, suggestions: list) -> bool:
    common_passwords = ["password", "123", "456", "qwerty", "abc123", "zxcv","asdf"]
    for word in common_passwords:
        if word in password.lower():
            suggestions.append("Password should not contain common words.")
            return False
    if re.search(r'(.)\1{2,}', password):
        suggestions.append("Password should not contain repeated characters.")
        return False
    return True