import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    full_path=os.path.join(working_directory, directory)
    abs_path_fullp=os.path.abspath(full_path)
    abs_work_dir=os.path.abspath(working_directory)

    if not abs_path_fullp.startswith(abs_work_dir):
        return (f'Error: Cannot list "{directory}" as it is outside the permitted working directory')

    if not os.path.isdir(abs_path_fullp):
        return (f'Error: "{directory}" is not a directory')
    try:
        dir_list=os.listdir(abs_path_fullp)

        dir_content=[]
        for item in dir_list:
            item_full_path = os.path.join(abs_path_fullp, item)
            dir_content.append(f"- {item}: file_size={os.path.getsize(item_full_path)} bytes, is_dir={os.path.isdir(item_full_path)}")
        return '\n'.join(dir_content)
    except Exception as e:
        return "Error:"+ str(e)

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "working_directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)

