
import base64
import json
import urllib.request
import urllib.error
from pathlib import Path
from PIL import Image
from io import BytesIO


OLLAMA_URL = "http://localhost:11434/api/generate"

VISION_MODEL = "qwen2.5vl:3b"


def describe_image(image_path):

    image_path = Path(image_path)

    if not image_path.exists():
        raise FileNotFoundError(
            f"Image not found: {image_path}"
        )

    # Read image and convert it into Base64
    with Image.open(image_path) as image:
        image = image.convert("RGB")

    # Resize large images while preserving aspect ratio
        image.thumbnail((1200, 1200))

        buffer = BytesIO()
        image.save(buffer, format="JPEG", quality=85)

        image_base64 = base64.b64encode(
        buffer.getvalue()
        ).decode("utf-8")

    prompt = """
    Analyze this image extracted from a PDF document.

    Identify:
    1. Whether it is a chart, graph, table, diagram, logo,
       photograph or illustration.
    2. Its title and main purpose, if visible.
    3. All readable labels, values, percentages and text.
    4. Important relationships or trends shown.
    5. Any information that is unclear or unreadable.

    Important:
    - Describe only what is visible in the image.
    - Do not invent missing values or information.
    - If something cannot be read, say so.
    - Return a clear, structured description.
    """

    payload = {
        "model": VISION_MODEL,
        "prompt": prompt,
        "images": [image_base64],
        "stream": False,
        "options": {
            "temperature": 0
        }
    }

    request = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    try:
        with urllib.request.urlopen(
            request, timeout=300
        ) as response:

            result = json.loads(
                response.read().decode("utf-8")
            )

        return result["response"].strip()

    except urllib.error.URLError as error:
        raise RuntimeError(
            f"Could not connect to Ollama: {error}"
        )
