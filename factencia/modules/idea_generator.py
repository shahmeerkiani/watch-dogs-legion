import pandas as pd
from pytrends.request import TrendReq

class IdeaGenerator:
    def __init__(self):
        self.pytrends = TrendReq(hl='en-US', tz=360)

    def get_trending_ideas(self):
        """
        Get a list of trending topics from Google Trends.
        """
        try:
            today_searches_df = self.pytrends.today_searches(pn='US')
            return today_searches_df.tolist()
        except Exception as e:
            print(f"Error fetching trending topics: {e}")
            print("Using fallback list of topics.")
            return [
                "The Secrets of the Deepest Ocean Trenches",
                "What If the Moon Disappeared?",
                "The Science Behind Mirages",
                "The World's Most Venomous Animals",
                "How Do Birds Navigate During Migration?",
                "The Surprising Intelligence of Crows",
                "The History of the Universe in 60 Seconds",
                "What Causes the Northern Lights?",
                "The Incredible Engineering of Ant Colonies",
                "The Future of Artificial Intelligence",
            ]

    def generate_idea(self):
        """
        Generate a single video idea.
        """
        trending_topics = self.get_trending_ideas()
        if not trending_topics:
            return "Could not generate an idea."

        # Select a random topic
        import random
        topic = random.choice(trending_topics)

        # Format as a question
        return f"{topic.title()}?"

if __name__ == '__main__':
    idea_generator = IdeaGenerator()
    idea = idea_generator.generate_idea()
    print(f"Generated Idea: {idea}")
