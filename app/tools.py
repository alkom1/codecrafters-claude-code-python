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

ALL_TOOLS = {
	"read_file": ReadFileTool,
}