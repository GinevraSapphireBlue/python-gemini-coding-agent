from google.genai import types
from functions.get_files_info import schema_get_files_info, get_files_info
from functions.get_file_content import schema_get_file_content, get_file_content
from functions.write_file import schema_write_file, write_file
from functions.run_python_file import schema_run_python_file, run_python_file

available_functions = types.Tool(
    function_declarations=[schema_get_files_info,
                           schema_get_file_content,
                           schema_write_file,
                           schema_run_python_file],
)

def call_function(function_call, verbose=False):
    if verbose:
        print(f"Calling function: {function_call.name}({function_call.args})")
    else:
        print(f" - Calling function: {function_call.name}")

    success, function_to_execute = __get_function(function_call)
    if success:
        args = dict(function_call.args) if function_call.args else {}
        args['working_directory'] = './calculator'
        function_result = function_to_execute(**args)
        if isinstance(function_result, dict) or isinstance(function_result, list):
            formatted_result = {'items': function_result}
        else:
            formatted_result = {'result': function_result}
        return types.Content(
            role='tool',
            parts=[
                types.Part.from_function_response(
                    name=function_call.name,
                    response=formatted_result,
                )
        ])
    else:
        function_not_found = function_to_execute
        return function_not_found

def __get_function(function_call):
    function_map = {
        'get_files_info': get_files_info,
        'get_file_content': get_file_content,
        'write_file': write_file,
        'run_python_file': run_python_file,
    }

    function_name = function_call.name if function_call.name else ''

    try:
        return True, function_map[function_name]
    except Exception as e:
        return False, types.Content(
            role='tool',
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={'error': f"Unknown function: {function_name}"},
                )
            ],
)