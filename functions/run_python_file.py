import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if valid_target_dir != True:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory' 
        if not os.path.isfile(target_dir):
            return f'Error: "{file_path}" does not exist or is not a regular file' 
        if not target_dir.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python",target_dir]
        if args != None:
            command.extend(args)
        sub_output = subprocess.run(command, capture_output=True, text=True, timeout=30)
        parts = [] 
    
        if sub_output.returncode != 0:
            parts.append(f"Process exited with code {sub_output.returncode}")
        if not sub_output.stdout and not sub_output.stderr:
            parts.append("No output produced")
        if sub_output.stdout: 
            parts.append(f"STDOUT:{sub_output.stdout}")
        if sub_output.stderr:
            parts.append(f"STDERR:{sub_output.stderr}")
        return "\n".join(parts)
    except Exception as e:
        return f"Error: Can't execute file {e}"

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description= "Runs target file as a subprocess and returns any output",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="provides the file path to target file, relative to the working directory (default is the working directory itself)",
            ),
            "args" :types.Schema(
                type=types.Type.ARRAY,
                description="provides optional arguments for the function being called, default in None",
                items=types.Schema(
                    type=types.Type.STRING,
                    description="single arguments",
                ),    
            ),
        },
        required=["file_path"],
    ),
)

