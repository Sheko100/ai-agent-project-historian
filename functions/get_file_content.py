import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        abs_path = os.path.abspath(working_directory)

        target_path = os.path.normpath(os.path.join(abs_path, file_path))

        in_context = os.path.commonpath([target_path, abs_path]) == abs_path

        if not in_context:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_path) as file:
            data = file.read(MAX_CHARS)
            if file.read(1):
                data += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
            return data

    except Exception as e:
        return f'Error: {e}'

schema_get_file_content = {
    "type": "function",
    "function": {
        "name": "get_file_content",
        "description": "Opens and reads a specific file",
        "parameters": {
            "type": "object",
            "required": ["file_path"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path for the file which will be opened and read its content (default is the working directory itself)",
                },
            },
        },
    },
}
