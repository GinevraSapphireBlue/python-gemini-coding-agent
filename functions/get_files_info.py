import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    # Get absolute paths for working directory and target directory   
    try:
        work_dir_abspath = os.path.abspath(working_directory)
        target_dir_abspath = os.path.normpath(os.path.join(work_dir_abspath, directory))
    except Exception as e:
        return f"Error: {e}"

    # Check whether target directory is within working directory
    try:
        valid_target_dir = os.path.commonpath([work_dir_abspath, target_dir_abspath]) == work_dir_abspath

        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if not os.path.isdir(target_dir_abspath):
            return f'Error: "{directory}" is not a directory'
    except Exception as e:
        return f"Error: {e}"
        
    dir_contents = []
    for file in os.listdir(target_dir_abspath):
        try:
            file_path = os.path.join(target_dir_abspath, file)
            file_info = {
                'name': file,
                'file_size': os.path.getsize(file_path),
                'is_dir': os.path.isdir(file_path)
            }
            dir_contents.append(file_info)  
        except Exception as e:
            return f"Error: {e}"
    return dir_contents
    
schema_get_files_info = types.FunctionDeclaration(
    name='get_files_info',
    description='Lists files in a specified directory relative to the working directory, providing file size and directory status',
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            'directory': types.Schema(
                type=types.Type.STRING,
                description='Directory path to list files from, relative to the working directory (default is the working directory itself)',
            ),
        },
    ),
)