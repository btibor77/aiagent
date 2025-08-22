# test_cases = [
#     (".", "Result for current directory:"),
#     ("pkg", "Result for 'pkg' directory:"),
#     ("/bin", "Result for '/bin' directory:"),
#     ("../", "Result for '../' directory:"),
# ]
# test_cases = ["main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]
# test_cases = [("calculator", "lorem.txt", "wait, this isn't lorem ipsum"),
# ("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
# ("calculator", "/tmp/temp.txt", "this should not be allowed")]

from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file
# for dir, file, args in test_cases:
#     run_python_file(dir, file, args=args)

print(run_python_file("calculator", "main.py"))
print(run_python_file("calculator", "main.py", ["3 + 5"]))
print(run_python_file("calculator", "tests.py"))
print(run_python_file("calculator", "../main.py"))
print(run_python_file("calculator", "nonexistent.py"))
# for directory, path, content in test_cases:
#     print(write_file(directory, path, content))
    # print(f"{header}\n{result}")
# for file in test_cases:
#     result = write_file("calculator", file)
#     print (result)

