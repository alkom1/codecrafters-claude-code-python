from typing import Dict, Any


class Tool:
	@staticmethod
	def define() -> Dict[str, Any]:
		raise NotImplementedError("Tool subclasses must implement the define method")
	@staticmethod
	def execute(**kwargs) -> Any:
		raise NotImplementedError("Tool subclasses must implement the execute method")


class ReadFileTool(Tool):
	@staticmethod
	def define() -> Dict[str, Any]:
		return {
			"type": "function",
			"function": {
				"name": "read_file",
				"description": "Read and return the contents of a file",
				"parameters": {
					"type": "object",
					"properties": {
						"file_path": {
							"type": "string",
							"description": "The path to the file to read"
						}
					},
					"required": ["file_path"]
				}
			}
		}
	
	@staticmethod
	def execute(**kwargs) -> Any:
		file_path = kwargs.get("file_path")
		if not file_path:
			return "Error: 'file_path' argument is required"
		try:
			with open(file_path, "r") as f:
				return f.read()
		except Exception as e:
			return f"Error reading file: {str(e)}"


class WriteFileTool(Tool):
	@staticmethod
	def define() -> Dict[str, Any]:
		return {
			"type": "function",
			"function": {
				"name": "write_file",
				"description": "Write content to a file",
				"parameters": {
					"type": "object",
					"properties": {
						"file_path": {
							"type": "string",
							"description": "The path to the file to write to"
						},
						"content": {
							"type": "string",
							"description": "The content to write to the file"
						}
					},
					"required": ["file_path", "content"]
				}
			}
		}
	
	@staticmethod
	def execute(**kwargs) -> Any:
		file_path = kwargs.get("file_path")
		content = kwargs.get("content")
		if not file_path or content is None:
			return "Error: 'file_path' and 'content' arguments are required"
		try:
			with open(file_path, "w") as f:
				f.write(content)
			return f"Successfully wrote to {file_path}"
		except Exception as e:
			return f"Error writing to file: {str(e)}"

class BashTool(Tool):
	@staticmethod
	def define() -> Dict[str, Any]:
		return {
			"type": "function",
			"function": {
				"name": "bash",
				"description": "Execute a bash command and return the output",
				"parameters": {
					"type": "object",
					"properties": {
						"command": {
							"type": "string",
							"description": "The bash command to execute"
						}
					},
					"required": ["command"]
				}
			}
		}
	
	@staticmethod
	def execute(**kwargs) -> Any:
		import subprocess
		command = kwargs.get("command")
		if not command:
			return "Error: 'command' argument is required"
		try:
			result = subprocess.run(command, shell=True, capture_output=True, text=True)
			return result.stdout if result.returncode == 0 else f"Error executing command: {result.stderr}"
		except Exception as e:
			return f"Error executing command: {str(e)}"

ALL_TOOLS = {
	"read_file": ReadFileTool,
	"write_file": WriteFileTool,
	"bash": BashTool,
}