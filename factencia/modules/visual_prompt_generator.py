class VisualPromptGenerator:
    def generate_prompts(self, script):
        """
        Convert a script into a list of visual prompts.
        """
        print("Generating visual prompts from script...")

        # Split the script into lines
        lines = script.strip().split('\n')

        # Extract prompts from lines before "[Pause for visuals]"
        prompts = []
        for i, line in enumerate(lines):
            if "[Pause for visuals]" in line and i > 0:
                # Use the previous line as the prompt
                prompt = lines[i - 1].strip()
                if prompt:
                    prompts.append(prompt)

        # If no prompts were extracted, create a generic one
        if not prompts:
            prompts.append("A visually stunning representation of the video's main topic.")

        return prompts

if __name__ == '__main__':
    visual_prompt_generator = VisualPromptGenerator()
    script = """
    (Hook) Have you ever wondered about the science behind rainbows?

    (Fact Explanation) Well, the truth is fascinating. The Science Behind Rainbows? is a complex topic, but here's a quick rundown.
    [Pause for visuals]
    It all starts with sunlight and raindrops.
    [Pause for visuals]
    And that's how a beautiful rainbow is formed!

    (CTA) If you found this interesting, subscribe for more daily facts!
    """
    prompts = visual_prompt_generator.generate_prompts(script)
    print("\n--- Generated Prompts ---")
    for i, prompt in enumerate(prompts):
        print(f"{i + 1}: {prompt}")
