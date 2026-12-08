from google import genai
from google.cloud import secretmanager

secret_client = secretmanager.SecretManagerServiceClient()
api_key = secret_client.access_secret_version(
    request=secretmanager.AccessSecretVersionRequest(
        name="projects/27635030760/secrets/api_key/versions/1"
    )
).payload.data.decode("UTF-8")

client = genai.Client(api_key=api_key)
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents="Hello!"
)
print(response.text)
