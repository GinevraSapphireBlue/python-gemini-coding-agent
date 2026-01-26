import os
from google.genai import types

def write_file(working_directory, file_path, content):
    # Get absolute paths
    try:
        work_dir_abspath = os.path.abspath(working_directory)
        file_abspath = os.path.normpath(os.path.join(work_dir_abspath, file_path))
    except Exception as e:
        return f"Error: {e}"
    
    # Check whether target file_path is within working directory, make sure all directories in the path exist
    try:
        valid_file_path = os.path.commonpath([work_dir_abspath, file_abspath]) == work_dir_abspath
        if not valid_file_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if os.path.isdir(file_abspath):
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(file_abspath), exist_ok=True)
    except Exception as e:
        return f"Error: {e}"
    
    # Write content to file
    try:
        with open(file_abspath, 'w') as file:
            file.write(content) > 0
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: {e}"
    
schema_write_file = types.FunctionDeclaration(
    name='write_file',
    description='Writes content to file specified relative to the working directory',
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            'file_path': types.Schema(
                type=types.Type.STRING,
                description='File name or file path of file to write to, relative to the working directory',
            ),
            'content': types.Schema(
                type=types.Type.STRING,
                description='Content to be written to file'
            )
        },
    ),
)