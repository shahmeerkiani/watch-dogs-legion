def generate_ideas(num_ideas=5):
    """
    Generates a list of video ideas.
    """
    ideas = [
        "What if the Earth was flat?",
        "The science behind dreaming",
        "The world's most expensive materials",
        "The history of the internet",
        "Unsolved mysteries of the universe"
    ]
    return ideas[:num_ideas]

if __name__ == "__main__":
    ideas = generate_ideas()
    for idea in ideas:
        print(idea)
