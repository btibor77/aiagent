import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    full_path = os.path.join(working_directory, file_path)
    abs_path_fullp = os.path.abspath(full_path)
    abs_work_dir = os.path.abspath(working_directory)

    if not abs_path_fullp.startswith(abs_work_dir):
        return (f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory')

    if not os.path.isfile(abs_path_fullp):
        return f'Error: File "{file_path}" not found.'
    if not abs_path_fullp.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        command = ["python3", abs_path_fullp] + args
        ans = subprocess.run(command, cwd=abs_work_dir, timeout=30, capture_output=True, text=True)
        ans_list = []
        if ans.stdout:
            ans_list.append(f'STDOUT: {ans.stdout}')
        if ans.stderr:
            ans_list.append(f'STDERR: {ans.stderr}')
        if ans.returncode != 0:  # non-zero means error
            ans_list.append(f'Process exited with code {ans.returncode}')

        # Only if nothing was added to the list
        if not ans_list:
            return "No output produced"

        return '\n'.join(ans_list)
    except Exception as e:
        return f"Error: executing Python file: {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute python files.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to get  file content  from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute, relative to the working directory.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,  # Array, not STRING
                items=types.Schema(type=types.Type.STRING),
                description="Optional arguments to pass to the Python file.",
            ),
        },
        required=["file_path"],
    ),
)

