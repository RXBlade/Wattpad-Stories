import os
import json
from datetime import datetime

def test_ingest():
    # Prepare a sample input file
    input_path = "story_inbox/sample_story.txt"
    with open(input_path, 'w', encoding='utf-8') as file:
        file.write("Sample Title\\nThis is the first part of the story.")

    # Run the ingestion command
    os.system(f"python -m apps.cli.main ingest {input_path}")

    # Check if the manifest was generated correctly
    output_dir = "temp/manifests/raw/"
    output_files = os.listdir(output_dir)
    assert len(output_files) == 1, f"Expected exactly one manifest file in {output_dir}, but found: {output_files}"

    manifest_path = os.path.join(output_dir, output_files[0])
    with open(manifest_path, 'r', encoding='utf-8') as manifest_file:
        manifest_data = json.load(manifest_file)

    # Validate the manifest content
    assert "story_id" in manifest_data
    assert "source_path" in manifest_data and manifest_data["source_path"] == input_path
    assert "source_type" in manifest_data and manifest_data["source_type"] == "txt"
    assert "title" in manifest_data and manifest_data["title"] == "Sample Title"
    assert "raw_text" in manifest_data and manifest_data["raw_text"].strip() == "This is the first part of the story."
    assert "created_at" in manifest_data
    assert "pipeline_stage" in manifest_data and manifest_data["pipeline_stage"] == "ingest"
    assert "status" in manifest_data and manifest_data["status"] == "completed"

    print("Ingestion test passed.")