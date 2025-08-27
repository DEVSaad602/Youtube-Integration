from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from google_auth_oauthlib.flow import InstalledAppFlow

# Authenticate and build service
scopes = ["https://www.googleapis.com/auth/youtube.upload"]
flow = InstalledAppFlow.from_client_secrets_file("client_secrets.json", scopes)
credentials = flow.run_local_server(port=0, open_browser=False)
youtube = build("youtube", "v3", credentials=credentials)

# Video metadata and file path
body = {
    "snippet": {
        "title": "Test Video Title",
        "description": "Test video description",
        "categoryId": "22",  # People & Blogs category
        "tags": ["test", "upload"]
    },
    "status": {
        "privacyStatus": "private"
    }
}

media = MediaFileUpload("sample.mp4", chunksize=-1, resumable=True)

# Execute the insert request
request = youtube.videos().insert(
    part="snippet,status",
    body=body,
    media_body=media
)

response = None
while response is None:
    status, response = request.next_chunk()
    if status:
        print(f"Uploading... {int(status.progress() * 100)}%")

print(f"Upload complete! Video ID: {response['id']}")