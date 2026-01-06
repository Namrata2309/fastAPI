import requests

url = "http://localhost:8000/analyze-reports/"
files = [("files", open("image1.jpg", "rb")), 
         ("files", open("image2.jpg", "rb")),
         ("files", open("image3.jpg", "rb"))]
response = requests.post(url, files=files)
print(response.json())