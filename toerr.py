import sys
import json
import subprocess
from google import genai
from google.genai import types
from dotenv import load_dotenv
from pydantic import BaseModel, Field, ValidationError, errors
from rich.console import Console
from rich.panel import Panel
from rich.markdown import Markdown
from rich.text import Text


class ErrorExplanation(BaseModel):
    official_error: str = Field(description="The short, official name of the error (e.g., 'Segmentation fault (core dumped)')")
    human_explanation: str = Field(description="A clear, beginner-friendly explanation of why this error happens in computer science terms.")
    location: str = Field(description="The specific file and line number where the crash occurred, if available.")
    suggested_fix: str = Field(description="Actionable advice on how to fix the code, without just giving away the direct answer.")

class ErrorReport(BaseModel):
    errors: list[ErrorExplanation] = Field(description="A list of all distinct errors found in the crash output.")

class CommandRunner:
    def __init__(self, command: list):
        self.command = command
        self.stdout = ""
        self.stderr = ""
        self.returncode = 0

    def execute(self) -> bool:
        try:
            result = subprocess.run(
                self.command,
                capture_output=True,
                text=True
            )
            self.stdout = result.stdout
            self.stderr = result.stderr
            self.returncode = result.returncode
            return self.returncode == 0
        except FileNotFoundError:
            self.stderr = f"Error: The command '{self.command[0]}' does not exist."
            self.returncode = 1
            return False

class AIAnalyzer:
    def __init__(self):
        load_dotenv()
        self.client = genai.Client()
        self.model = 'gemini-2.5-flash'
        self.system_instruction = """
        You are an expert Computer Science mentor helping a student debug their code.
        You will receive a raw, messy error traceback from a terminal.
        Your job is to translate that error into plain English.
        Do not solve the problem for them entirely. Explain the underlying CS concept 
        (e.g., unallocated pointers, index out of bounds) so they learn how to fix it themselves.
        """
    def explain_error(self, raw_error_text: str) -> dict:
        
        print("🧠 Connecting to Gemini API...")
        
        config = types.GenerateContentConfig(
            system_instruction=self.system_instruction,
            response_mime_type="application/json",
            response_schema=ErrorReport,
        )

        try:
            response = self.client.models.generate_content(
                model=self.model,
                contents=raw_error_text,
                config=config
            )
            
            # Convert the returned JSON string back into a Python dictionary
            return json.loads(response.text)
            
        except Exception as e:
            print(f"API Error: Failed to connect to Gemini. ({e})")
            return None

class TerminalFormatter:
    def __init__(self):
        self.console = Console()

    def print_analyzing(self):
        """Prints a cool status message while waiting for the AI."""
        self.console.print("\n[bold cyan]🧠 toerr is analyzing the crash...[/bold cyan]")

    def print_explanation(self, report: dict):
        """Loops through the list of errors and prints a panel for each."""
        
        # Grab the list of errors from the dictionary
        error_list = report.get('errors', [])
        
        for error in error_list:
            content = f"""
**The Concept:**
{error['human_explanation']}

**Where to look:**
`{error['location']}`

**How to fix it:**
{error['suggested_fix']}
"""
            markdown_text = Markdown(content)
            panel = Panel(
                markdown_text, 
                title=f"[bold red]❌ {error['official_error']}[/bold red]",
                border_style="red",
                expand=False
            )
            
            self.console.print("\n")
            self.console.print(panel)

def main():
    if len(sys.argv) < 2:
        print("Usage: python toerr.py <command>")
        sys.exit(1)

    target_command = sys.argv[1:]
    print(f"🚀 toerr is running: {' '.join(target_command)}...\n")

    runner = CommandRunner(target_command)
    success = runner.execute()

    if success:
        print("✅ Success! Your program ran perfectly.\n")
        print(runner.stdout)
    else:
        formatter = TerminalFormatter()
        formatter.print_analyzing()
        
        analyzer = AIAnalyzer()
        explanation = analyzer.explain_error(runner.stderr)
        
        if explanation:
            formatter.print_explanation(explanation)

if __name__ == "__main__":
    main()