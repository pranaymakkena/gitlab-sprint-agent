from google import genai

client = genai.Client(
    vertexai=True,
    project="devpost-gitlab",
    location="us-central1",
)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Create a sprint plan for a project with login bugs, upload bugs, documentation work, and dark mode feature requests."
)

print(response.text)