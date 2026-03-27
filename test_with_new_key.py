import google.generativeai as genai

# Replace this with the API key you see after clicking "Show key"
API_KEY = "PASTE_YOUR_API_KEY_HERE"  
genai.configure(api_key=API_KEY)

try:
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content("Hello, can you respond with a simple greeting?")
    print("API Test Successful!")
    print("Response:", response.text)
except Exception as e:
    print("API Test Failed!")
    print("Error:", str(e))
