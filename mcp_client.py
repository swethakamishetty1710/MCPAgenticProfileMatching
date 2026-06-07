import json


class MCPClient:

    def __init__(self, server):
        self.server = server

    def call(
        self,
        method,
        params=None
    ):

        params = params or {}

        request = {
            "jsonrpc": "2.0",
            "method": method,
            "params": params,
            "id": 1
        }

        response = self.server.handle_request(
            request
        )

        if "error" in response:

            raise Exception(
                response["error"]["message"]
            )

        return response["result"]