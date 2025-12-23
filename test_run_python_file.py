
from functions.run_python_file import run_python_file   

def main():
    result_current = run_python_file("calculator", "main.py")
    print(result_current)
    result_current = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result_current)
    result_current = run_python_file("calculator", "tests.py")
    print(result_current)
    result_current = run_python_file("calculator", "../main.py")
    print(result_current) 
    result_current = run_python_file("calculator", "nonexistent.py")
    print(result_current)
    result_current = run_python_file("calculator", "lorem.txt")
    print(result_current)

if __name__ == "__main__":
    main()
