import sys
import os

# Add the src directory to the Python path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'src')))

from idea_generator.generator import generate_ideas

def test_generate_ideas():
    """
    Tests that the generate_ideas function returns the correct number of ideas.
    """
    ideas = generate_ideas(num_ideas=3)
    assert len(ideas) == 3

    ideas = generate_ideas(num_ideas=5)
    assert len(ideas) == 5

if __name__ == "__main__":
    test_generate_ideas()
    print("All tests passed!")
