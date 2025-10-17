def generate_response(prompt_type, prompt_text):
    """
    Simulates AI responses based on how detailed the prompt is.
    """
    if prompt_type == "vague":
        return f"'{prompt_text}' is too broad. The AI gives a general answer.\n\nExample: Technology helps humans in many ways."
    elif prompt_type == "specific":
        return f"'{prompt_text}' is clearer. The AI focuses better.\n\nExample: Artificial intelligence powers self-driving cars using sensors and algorithms."
    elif prompt_type == "contextual":
        return f"'{prompt_text}' gives clarity and context. The AI responds thoughtfully.\n\nExample: For kids — AI in self-driving cars helps prevent accidents by detecting obstacles faster than humans."
    else:
        return "Unknown prompt type."


def prompt_engineering_activity():
    print("🎯 AI Prompt Engineering Demo (Offline)")
    print("We'll see how better prompts produce better results — without using any API.\n")

    vague_prompt = input("Step 1 Enter a vague prompt (e.g., 'Tell me about technology'): ")
    print("\n AI's response to vague prompt:")
    print(generate_response("vague", vague_prompt))

    specific_prompt = input("\nStep 2 Make it more specific (e.g., 'Explain how AI works in self-driving cars'): ")
    print("\n AI's response to specific prompt:")
    print(generate_response("specific", specific_prompt))

    context_prompt = input("\nStep 3 Add context (e.g., 'Explain how AI helps reduce accidents in self-driving cars for kids'): ")
    print("\n AI's response with context:")
    print(generate_response("contextual", context_prompt))

prompt_engineering_activity()
