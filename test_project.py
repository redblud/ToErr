from project import get_command_string, is_crash, format_status_message

def test_get_command_string():
    assert get_command_string(["gcc", "crash.c"]) == "gcc crash.c"
    assert get_command_string(["python", "script.py", "--fast"]) == "python script.py --fast"

def test_is_crash():
    assert is_crash(0) == False
    assert is_crash(1) == True
    assert is_crash(139) == True 

def test_format_status_message():
    assert "✅ Success" in format_status_message(True)
    assert "❌ Crash" in format_status_message(False)