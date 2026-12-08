from google import genai
from google.genai import types
client = genai.Client(
enterprise=True, project="project-c676f5de-a0a6-4a67-a25", location="global",
)
# If your image is stored in Google Cloud Storage, you can use the from_uri class method to create a Part object.
IMAGE_URI = "gs://demokrish/download.jpg"
model = "gemini-3.5-flash-lite"
response = client.models.generate_content(
model=model,
contents=[
  "What is This image about?",
   types.Part.from_uri(
     file_uri=IMAGE_URI,
     mime_type="image/jpeg",
   ),
],
)

print("__________________________________________________________________")
print(response.text)
print("__________________________________________________________________")