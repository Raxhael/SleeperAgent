import os
from google.genai import types

def write_file(working_directory, file_path, content):
    working_dir_abs = os.path.abspath(working_directory)
    target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
    valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    if valid_target_dir != True:
        return  f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'   
    if os.path.isdir(target_dir):
        return  f'Error: Cannot write to "{file_path}" as it is a directory'   
    try:
        os.makedirs(os.path.dirname(target_dir), exist_ok=True)
        with open(target_dir, 'w') as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e} Writing file failed"



schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="replaces target files content with argument passed in under content",
    parameters=types.Schema(
        type=types.Type.OBJECT,
            properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="provides the file path to target file, relative to the working directory (default is the working directory itself)"
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Provides the new content for target file"
            )
        },
    ),
)

