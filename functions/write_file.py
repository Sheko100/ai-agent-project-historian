import os
from config import MAX_CHARS

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        abs_path = os.path.abspath(working_directory)

        target_path = os.path.normpath(os.path.join(abs_path, file_path))

        in_context = os.path.commonpath([target_path, abs_path]) == abs_path

        if not in_context:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if os.path.isdir(target_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(name=file_path, exist_ok=True)

        with open(target_path, 'w') as file:
            file.write(content)

    except Exception as e:
        return f'Error: {e}'

    return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = {
    "type": "function",
    "function": {
        "name": "write_file",
        "description": "Opens and writes contents into files, it overites the file content",
        "parameters": {
            "type": "object",
            "required": ["file_path", "content"],
            "properties": {
                "file_path": {
                    "type": "string",
                    "description": "Path to the file which will be written into it (default is the working directory itself)",
                },
                "content": {
                    "type": "string",
                    "description": "The content which will be written into the specfied file",
                },
            },
        },
    },
}
