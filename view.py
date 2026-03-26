from controller import AuctionController


class AuctionView:

    def __init__(self):

        self.controller = AuctionController()


    def show_menu(self):

        print("\n===== Farmer Auction System =====")

        print("1 Register Farmer")
        print("2 Register Retailer")
        print("3 Add Product")
        print("4 Place Bid")
        print("5 Add Review")
        print("6 Create Support Ticket")
        print("7 Show Farmers")
        print("8 Show Retailers")
        print("9 Show Products")
        print("10 Finalize Auction")
        print("11 Exit")


    def register_farmer_view(self):

        userid = int(input("Enter userid: "))
        name = input("Enter username: ")
        phone = input("Enter phone: ")
        place = input("Enter place: ")

        self.controller.register_farmer(userid, name, phone, place)


    def register_retailer_view(self):

        userid = int(input("Enter userid: "))
        name = input("Enter username: ")
        phone = input("Enter phone: ")
        place = input("Enter place: ")

        self.controller.register_retailer(userid, name, phone, place)


    def add_product_view(self):

        prodid = int(input("Enter Product ID: "))
        prodname = input("Enter Product Name: ")
        farmid = int(input("Enter Farmer ID: "))

        self.controller.add_product(prodid, prodname, farmid)


    def place_bid_view(self):

        bidid = int(input("Enter Bid ID: "))
        prodid = int(input("Enter Product ID: "))
        retid = int(input("Enter Retailer ID: "))
        amount = float(input("Enter Bid Amount: "))

        self.controller.place_bid(bidid, prodid, retid, amount)


    def add_review_view(self):

        reviewid = int(input("Enter Review ID: "))
        retid = int(input("Enter Retailer ID: "))
        farmid = int(input("Enter Farmer ID: "))
        rating = int(input("Enter Rating: "))

        self.controller.add_review(reviewid, retid, farmid, rating)


    def support_ticket_view(self):

        ticketid = int(input("Enter Ticket ID: "))
        userid = int(input("Enter User ID: "))
        message = input("Enter message: ")

        self.controller.create_support_ticket(ticketid, userid, message)


    def show_farmers_view(self):

        self.controller.show_farmers()


    def show_retailers_view(self):

        self.controller.show_retailers()


    def show_products_view(self):

        self.controller.show_products()


    def finalize_auction_view(self):

        product_id = int(input("Enter Product ID to finalize auction: "))

        self.controller.finalize_auction(product_id)