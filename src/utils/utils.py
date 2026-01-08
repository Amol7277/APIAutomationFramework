class Utils:

    def common_json_header(self):
        headers = {
            "Content-Type": "application/json"
        }
        return headers

    def common_XML_header(self):
        headers = {
            "Content-Type": "application/XML"
        }
        return headers

    def common_header_put_patch_delete_basic_auth(self, basic_auth_value):
        headers = {
            "Content-Type": "application/json",
            "Authorization": "Basic str(basic_auth_value)"
        }
        return headers

    def common_header_put_patch_delete_bearer_auth(self, api_token):
        headers = {
            "Content-Type": "application/json",
            "Authorization": "Bearer" + str(api_token)
        }
        return headers

    def common_header_put_patch_delete_cookie_auth(self, token):
        headers = {
         "Content-Type" : "application/json",
         "Accept": "application/json",
         "Cookie" : "token=" + str(token)
        }
        return headers

    def read_csv_file(self):
        pass

    def read_env_file(self):
        pass

    def read_database(self):
        pass
