# API Constants - Class which contain all the endpoints
#  keep
# restfulbooker api, /booking, booking/id , /auth, /ping
class API_contants:
    def base_url(self):
        return  "https://restful-booker.herokuapp.com/"
    def get_token(self):
        return  "https://restful-booker.herokuapp.com/auth"

    def get_booking(self,bookingID):
        return "https://restful-booker.herokuapp.com/booking/" + str(bookingID)

    def create_booking(self):
        return "https://restful-booker.herokuapp.com/booking/"

    # Update -> PUT, PATCH, DELETE - bookingId
    def update_put_patch_delete_booking(self, bookingID):
        return "https://restful-booker.herokuapp.com/booking/" + str(bookingID)






