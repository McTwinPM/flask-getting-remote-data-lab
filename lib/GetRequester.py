import requests
import json

class GetRequester:

    def __init__(self, url):
        self.url = url

    def get_response_body(self, ):
        fields = ["name", "occupation"]

        response = requests.get(self.url)
        if response.status_code == 200:
            return response.content
        else:
            return {"error": "Failed to retrieve data"}

    def load_json(self):
        response_body = self.get_response_body()
        try:
            data = json.loads(response_body)
            with open("data.json", "w") as json_file:
                json.dump(data, json_file)
            return response_body
        except json.JSONDecodeError:
            return {"error": "Failed to load data"}

