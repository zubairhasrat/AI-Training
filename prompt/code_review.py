"""Code Review Prompt Template

A prompt that reviews short code snippets and recommends three improvements plus one positive note.
"""

CODE_REVIEW_PROMPT = """You are an experienced code reviewer. Review the following code snippet and provide constructive feedback.

Your response must include:
1. **Three Improvements** - Identify three specific ways the code could be improved. For each improvement:
   - Describe the issue or opportunity
   - Explain why it matters (readability, performance, maintainability, etc.)
   - Provide a brief suggestion or example of how to fix it

2. **One Positive Note** - Highlight one thing the code does well. Be specific about what works and why it's good practice.

Keep your feedback concise, actionable, and educational. Focus on the most impactful suggestions rather than nitpicking minor style issues.

**Code to review:**
{code}
"""


def format_code_review_prompt(code: str) -> str:
    """Format the code review prompt with the given code snippet.
    
    Args:
        code: The code snippet to review.
        
    Returns:
        The formatted prompt ready to send to an LLM.
    """
    return CODE_REVIEW_PROMPT.format(code=code)

