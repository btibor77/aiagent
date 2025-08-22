import os
from calculator.config import *
from google.genai import types
def get_file_content(working_directory, file_path):
    full_path = os.path.join(working_directory, file_path)
    abs_path_fullp = os.path.abspath(full_path)
    abs_work_dir = os.path.abspath(working_directory)

    if not abs_path_fullp.startswith(abs_work_dir):
        return (f'Error: Cannot read "{file_path}" as it is outside the permitted working directory')

    if not os.path.isfile(abs_path_fullp):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(abs_path_fullp, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read():
                file_content_string += f"\n[...File {file_path} truncated at 10000 characters]"

            return file_content_string
    except Exception as e:
        return "Error:"+ str(e)
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Lists files content in the specified directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to get  file content  from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)