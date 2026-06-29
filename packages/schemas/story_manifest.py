from pydantic import BaseModel, Field
from typing import Optional

class StoryManifest(BaseModel):
    story_id: str = Field(..., description="Unique identifier for the story")
    source_path: str = Field(..., description="Path to the original source file")
    source_type: str = Field(..., description="Type of the source file (e.g., 'txt', 'md', 'json')")
    title: str = Field(..., description="Title extracted from the story")
    raw_text: str = Field(..., description="Raw text content of the story")
    created_at: int = Field(..., description="Timestamp when the manifest was created")
    pipeline_stage: str = Field(..., description="Current stage in the pipeline ('ingest')")
    status: str = Field(..., description="Status of the processing ('completed' or 'failed')")