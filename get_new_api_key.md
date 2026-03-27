# How to Get a New Google Gemini API Key

## Step 1: Create a New Google Cloud Project
1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Click on the project dropdown at the top
3. Click "NEW PROJECT"
4. Give it a name like "YouTube Summarizer"
5. Click "CREATE"

## Step 2: Enable Generative Language API
1. In your new project, go to [API Library](https://console.cloud.google.com/apis/library/generativelanguage.googleapis.com)
2. Click "ENABLE"

## Step 3: Create API Key
1. Go to [Credentials](https://console.cloud.google.com/apis/credentials)
2. Click "+ CREATE CREDENTIALS"
3. Select "API key"
4. Copy the API key
5. (Optional) Click "EDIT API KEY" to add restrictions for security

## Step 4: Update Your App
1. Open `app.py`
2. Replace line 6 with your new API key:
   ```python
   API_KEY = "YOUR_NEW_API_KEY_HERE"
   ```

## Step 5: Test the App
1. Run: `python app.py`
2. Go to http://localhost:8080
3. Try summarizing a YouTube video

## Security Tips
- Don't share your API key publicly
- Add IP restrictions if possible
- Monitor your API usage in Google Cloud Console
