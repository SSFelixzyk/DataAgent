import os
from pathlib import Path

class PromptService:
    def __init__(self):
        self.prompts_dir = Path(__file__).parent.parent / "prompts"
        
    def get_prompt(self, prompt_name: str) -> str:
        """
        Reads a prompt template from the prompts directory.
        """
        prompt_path = self.prompts_dir / f"{prompt_name}.txt"
        if not prompt_path.exists():
            raise FileNotFoundError(f"Prompt file not found: {prompt_path}")
            
        with open(prompt_path, "r", encoding="utf-8") as f:
            return f.read()

prompt_service = PromptService()
