from google import genai

client = genai.Client(api_key="AQ.Ab8RN6Ld8luZMbKWpwmI5mIoRDUtYe7n8gPRrIl0oYk-plXzqQ")

for model in client.models.list():
    print(model.name)