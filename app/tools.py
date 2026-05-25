from typing import Dict, Any


class Tool:
	@staticmethod
	def define() -> Dict[str, Any]:
		raise NotImplementedError("Tool subclasses must implement the define method")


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

ALL_TOOLS = {
	"read_file": ReadFileTool,
}