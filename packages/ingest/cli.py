import os
import json
from datetime import datetime
from pydantic import ValidationError

from packages.schemas.story_manifest import StoryManifest

def run(path):
    if not os.path.exists(path):
        print(f"Error: The file {path} does not exist.")
        return

    with open(path, 'r', encoding='utf-8') as file:
        raw_text = file.read()

    # Simple title extraction logic (can be improved)
    lines = raw_text.splitlines()
    if lines:
        title = lines[0].strip()
    else:
        title = "No Title"

    # Generate a unique story_id (can be improved)
    story_id = os.path.splitext(os.path.basename(path))[0]

    manifest_data = {
        "story_id": story_id,
        "source_path": path,
        "source_type": path.split('.')[-1],
        "title": title,
        "raw_text": raw_text,
        "created_at": int(datetime.now().timestamp()),
        "pipeline_stage": "ingest",
        "status": "completed"
    }

    try:
        manifest = StoryManifest(**manifest_data)
    except ValidationError as e:
        print(f"Error: Invalid manifest data - {e}")
        return

    output_path = f"temp/manifests/raw/{story_id}.json"
    with open(output_path, 'w', encoding='utf-8') as outfile:
        json.dump(manifest.dict(), outfile, indent=4)

    print(f"Manifest generated successfully: {output_path}")