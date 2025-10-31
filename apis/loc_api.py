from apis.base import BaseAPI

class LocAPI(BaseAPI):
    def __init__(self, base_url):
        super().__init__(base_url)

    def community(self, **kwargs):

        interface = '/admin-api/event/loc/community/page'
        data =   {
            'page': kwargs.get('page', '1'),
            'pageSize': kwargs.get('pageSize', '2'),
            'name': kwargs.get('name'),
            'dataFilter': kwargs.get('dataFilter', '1'),
            'startAllRate': kwargs.get('startAllRate'),
            'startExpPayRate': kwargs.get('startExpPayRate'),
            'startArpu': kwargs.get('startArpu'),
            'endAllRate': kwargs.get('endAllRate'),
            'endExpPayRate': kwargs.get('endExpPayRate'),
            'endArpu': kwargs.get('endArpu')
        }

        return self.get(interface, params=data)


