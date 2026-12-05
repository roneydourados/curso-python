class HttpRequest:
    def __index__(self, headers = None, body = None, path_params: dict = None):
        self.headers = headers
        self.body = body
        self.path_params = path_params