import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    # Get absolute paths
    try:
        work_dir_abspath = os.path.abspath(working_directory)
        file_abspath = os.path.normpath(os.path.join(work_dir_abspath, file_path))
    except Exception as e:
        return f"Error: {e}"
    # Check whether file is within working directory
    try:
        valid_file_path = os.path.commonpath([work_dir_abspath, file_abspath]) == work_dir_abspath
        if not valid_file_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(file_abspath):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if file_path.split('.')[-1] != 'py':
            return f'Error: "{file_path}" is not a Python file'
    except Exception as e:
        return f"Error: {e}"
    
    # Run file in subprocess
    try:
        command = ['python', file_abspath]
        if args and len(args) > 0:
            command.extend(args)
        
        completed_process = subprocess.run(cwd=work_dir_abspath,
                                    args=command,
                                    capture_output=True,
                                    text=True,
                                    timeout=30)
        
        output_str = ''
        if completed_process.returncode != 0:
            output_str += f'Process exited with code {completed_process.returncode}\n'
        if not completed_process.stdout and not completed_process.stderr:
            output_str += 'No output produced\n'
        if completed_process.stdout:
            output_str += f'STDOUT: {completed_process.stdout}'
        if completed_process.stderr:
            output_str += f'STDERR: {completed_process.stderr}'

        return output_str
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name='run_python_file',
    description='Runs specified python file in a new subprocess, restricted to context of working directory',
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            'file_path': types.Schema(
                type=types.Type.STRING,
                description='File name or file path of python script to execute, relative to the working directory',
            ),
            'args': types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING
                ),
                description='Arguments to provide python script being executed'
            )
        },
    ),
)