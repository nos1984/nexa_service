import os

import google.auth

if os.environ.get("GOOGLE_GENAI_USE_VERTEXAI") is True:
    _, project_id = google.auth.default()
    os.environ.setdefault("GOOGLE_CLOUD_PROJECT", project_id)
    os.environ["GOOGLE_CLOUD_LOCATION"] = "global"
    os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "True")

from . import agent


__all__ = ["agent"]
