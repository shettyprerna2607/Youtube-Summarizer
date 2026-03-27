import google.generativeai as genai

API_KEY = "AIzaSyAmeXA-WXpP8od4raN2V7-0jtGyrCkpo0c"
genai.configure(api_key=API_KEY)

try:
    model = genai.GenerativeModel('gemini-1.5-flash')
    response = model.generate_content("Hello, can you respond with a simple greeting?")
    print("API Test Successful!")
    print("Response:", response.text)
except Exception as e:
    print("API Test Failed!")
    print("Error:", str(e))
