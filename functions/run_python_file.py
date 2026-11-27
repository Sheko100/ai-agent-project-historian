import os
import subprocess

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:

    output_string = ""

    try:
        abs_path = os.path.abspath(working_directory)

        target_path = os.path.normpath(os.path.join(abs_path, file_path))

        in_context = os.path.commonpath([target_path, abs_path]) == abs_path

        if not in_context:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if target_path[-3:] != ".py":
            return f'Error: "{file_path}" is not a Python file'

        command = ["python3", target_path]
        if args:
            command.extend(args)

        prcs_output = subprocess.run(
                                command,
                                capture_output=True,
                                text=True,
                                timeout=30
                               )
        if prcs_output.returncode != 0:
            output_string += f'Process exited with code {prcs_output.returncode}\n'

        if not prcs_output.stderr and not prcs_output.stdout:
            output_string += "No output produced\n"
        elif prcs_output.stderr:
            output_string += f'STDERR: {prcs_output.stderr}'
        elif prcs_output.stdout:
            output_string += f'STDOUT: {prcs_output.stdout}'
        
    except Exception as e:
        return f"Error: executing Python file: {e}"

    return output_string

schema_run_python_file = {
    "type": "function",
    "function": {
        "name": "run_python_file",
        "description": "Exectues a python file content",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to a python file which will be executed (default is the working directory itself)",
                },
                "args": {
                    "type": "array",
                    "description": "Arguemnts of the function if there is any",
                    "items": {
                        "type": "string"
                    }
                },
            },
        },
    },
}
