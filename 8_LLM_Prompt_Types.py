
from ollama import chat

# Select the local LLM
Model = "llama3.2:1b"

# Define prompts
prompts = [
    "Explain recursion",

    "Explain recursion in Python in 3 simple points",

    """You are an experienced Python teacher.
    Explain recursion for a beginner.
    Give one simple example.""",

    """Convert programming languages to uppercase.

    Example 1:
    Input: python
    Output: PYTHON

    Example 2:
    Input: java
    Output: JAVA

    Input: javascript
    Output:"""
]

# Process each prompt
for index, prompt in enumerate(prompts, start=1):

    print("-" * 70)
    print("Prompt number:", index)
    print("Input Prompt:", prompt)

    response = chat(
        model=Model,
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    print("\nResponse from LLM:")
    print(response.message.content)
    print()
