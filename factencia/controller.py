from factencia.modules.idea_generator import IdeaGenerator
from factencia.modules.script_writer import ScriptWriter
from factencia.modules.metadata_generator import MetadataGenerator
from factencia.modules.visual_prompt_generator import VisualPromptGenerator
from factencia.modules.ai_video_creator import AIVideoCreator
from factencia.modules.auto_editor import AutoEditor
from factencia.modules.youtube_uploader import YouTubeUploader

class Controller:
    def __init__(self):
        self.idea_generator = IdeaGenerator()
        self.script_writer = ScriptWriter()
        self.metadata_generator = MetadataGenerator()
        self.visual_prompt_generator = VisualPromptGenerator()
        self.video_creator = AIVideoCreator()
        self.auto_editor = AutoEditor()
        self.youtube_uploader = YouTubeUploader()

    def run_pipeline(self):
        """
        Run the entire video creation and upload pipeline.
        """
        print("--- Starting Factencia OS Pipeline ---")

        # 1. Generate Idea
        idea = self.idea_generator.generate_idea()
        print(f"\n[1/7] Generated Idea: {idea}")

        # 2. Write Script
        script = self.script_writer.write_script(idea)
        print(f"\n[2/7] Generated Script:\n{script}")

        # 3. Generate Metadata
        metadata = self.metadata_generator.generate_metadata(idea, script)
        print(f"\n[3/7] Generated Metadata: {metadata}")

        # 4. Generate Visual Prompts
        visual_prompts = self.visual_prompt_generator.generate_prompts(script)
        print(f"\n[4/7] Generated Visual Prompts: {visual_prompts}")

        # 5. Create Video
        raw_video_path = self.video_creator.create_video(script, visual_prompts)
        print(f"\n[5/7] Created Raw Video: {raw_video_path}")

        # 6. Edit Video
        final_video_path = self.auto_editor.edit_video(raw_video_path)
        print(f"\n[6/7] Created Final Video: {final_video_path}")

        # 7. Upload Video
        upload_status, youtube_link = self.youtube_uploader.upload_video(final_video_path, metadata)
        print(f"\n[7/7] Uploaded Video: {upload_status}, {youtube_link}")

        print("\n--- Factencia OS Pipeline Complete ---")

if __name__ == '__main__':
    controller = Controller()
    controller.run_pipeline()
