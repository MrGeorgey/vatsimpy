import requests

def sendVRequest(url:str, method:str="GET", headers:dict={'Accept':'application/json'}, payload:dict={}) -> requests.Response:
    """Sends a request with default arguments.

    Args:
        url (str): URL of the API/Server
        method (str): Method of HTTP Request ("GET", "POST", "PATCH"...)
        headers (dict): Headers to attach to the query
        payload (dict): Payload/data to attach to the query

    Returns:
        requests.Response: Response from the API/Server
    """
    response = requests.request(method=method, url=url, headers=headers, data=payload)
    return response

if __name__ == "__main__":
    print(sendVRequest("https://httpbin.org/get"))