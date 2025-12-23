from functions.get_file_content import get_file_content

def main():
    result_current = get_file_content("calculator", "lorem.txt")
    print(f"Length of result: {len(result_current)}")
    print(f"Last 100 characters: {result_current[-100:]}")    
    result_current = get_file_content("calculator", "main.py")
    print(result_current)
    result_current = get_file_content("calculator", "pkg/calculator.py")
    print(result_current)
    result_current = get_file_content("calculator", "/bin/cat")
    print(result_current) 
    result_current = get_file_content("calculator", "pkg/does_not_exist.py")
    print(result_current)


if __name__ == "__main__":
    main()
