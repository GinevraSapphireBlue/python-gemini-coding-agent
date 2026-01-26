import os
from config import MAX_READ_LENGTH
from google.genai import types

def get_file_content(working_directory, file_path):
    # Calculate absolute paths
    try:
        work_dir_abspath = os.path.abspath(working_directory)
        file_abspath = os.path.normpath(os.path.join(work_dir_abspath, file_path))
    except Exception as e:
        return f"Error: {e}"
    # Check whether file is within working directory
    try:
        valid_file_path = os.path.commonpath([work_dir_abspath, file_abspath]) == work_dir_abspath
        if not valid_file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_abspath):
            return f'Error: File not found or is not a regular file: "{file_path}"'
    except Exception as e:
        return f"Error: {e}"
    # Read file contents
    try:
        with open(file_abspath, 'r') as file:
            file_content = file.read(MAX_READ_LENGTH)
            if file.read(1):
                file_content += f'[...File "{file_path}" truncated at {MAX_READ_LENGTH} characters]'
            return file_content
    except Exception as e:
        return f"Error: {e}"

schema_get_file_content = types.FunctionDeclaration(
    name='get_file_content',
    description='Returns contents of file, specified relative to the working directory',
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            'file_path': types.Schema(
                type=types.Type.STRING,
                description='File name or file path of file to print out, relative to the working directory',
            ),
        },
    ),
)

