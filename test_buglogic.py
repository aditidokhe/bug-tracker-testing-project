# test_buglogic.py

def add_bug(title, status):
    return {"title": title, "status": status}

def test_add_bug():
    bug = add_bug("Login error", "Open")
    assert bug["title"] == "Login error"
    assert bug["status"] == "Open"

def test_add_bug_with_empty_title():
    bug = add_bug("", "Open")
    assert bug["title"] == ""

def test_add_bug_with_invalid_status():
    bug = add_bug("Crash issue", "Invalid")
    assert bug["status"] == "Invalid"  # This test will help you detect bad inputs