#
# Use this script to run your program LOCALLY.
#
# Note: Changing this script WILL NOT affect how CodeCrafters runs your program.
#
# Learn more: https://codecrafters.io/program-interface

$ErrorActionPreference = 'Stop'

# Copied from .codecrafters/run.sh
#
# - Edit this to change how your program runs locally
# - Edit .codecrafters/run.sh to change how your program runs remotely
$SCRIPT_DIR = Split-Path -Parent $MyInvocation.MyCommand.Path
$env:PYTHONSAFEPATH = 1
$env:PYTHONPATH = $SCRIPT_DIR

& uv run `
	--project "$SCRIPT_DIR" `
	--quiet `
	-m app.main `
	@args
