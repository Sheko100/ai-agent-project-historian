import os

def get_files_info(working_directory: str, directory: str = ".") -> str:
    try:
        abs_path = os.path.abspath(working_directory)

        target_path = os.path.normpath(os.path.join(abs_path, directory))

        is_dir_inside = os.path.commonpath([target_path, abs_path]) == abs_path

        if not os.path.isdir(target_path):
            return f'Error: "{directory}" is not a directory'

        if not is_dir_inside:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        info_message = ''

        for item_name in os.listdir(target_path):
            item_path = os.path.normpath(os.path.join(target_path, item_name))
            item_size = os.path.getsize(item_path)
            isdir = os.path.isdir(item_path)
            info_message += f'- {item_name}: file_size={item_size} is_dir={isdir}\n'

        #return f'Success: "{directory}" is within the working directory'

        return info_message

    except Exception as e:
        return f'Error: {e}'

schema_get_files_info = {
    "type": "function",
    "function": {
        "name": "get_files_info",
        "description": "Lists files in a specified directory relative to the working directory, providing file size and directory status",
        "parameters": {
            "type": "object",
            "properties": {
                "directory": {
                    "type": "string",
                    "description": "Directory path to list files from, relative to the working directory (default is the working directory itself)",
                },
            },
        },
    },
}
