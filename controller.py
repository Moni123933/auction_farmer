from model import Farmer, Retailer, Product, Bid, Review, SupportTicket
class AuctionController:

    def __init__(self):

        self.farmers = []
        self.retailers = []
        self.products = []
        self.bids = []
        self.reviews = []
        self.support_tickets = []


    def register_farmer(self, userid, name, phone, place):
        farmer = Farmer(userid, name, phone, place)

        self.farmers.append(farmer)

        print("Farmer registered successfully")


    def register_retailer(self, userid, name, phone, place):

        retailer = Retailer(userid, name, phone, place)

        self.retailers.append(retailer)

        print("Retailer registered successfully")


    def add_product(self, prodid, prodname, farmid):

        for farmer in self.farmers:

            if farmer.userid == farmid:

                product = Product(prodid, prodname, farmid)

                self.products.append(product)

                print("Product added successfully")

                return

        print("Farmer not found. Cannot add product.")


    def place_bid(self, bidid, prodid, retid, amount):

        for product in self.products:

            if product.prodid == prodid:

                bid = Bid(bidid, prodid, retid, amount)

                self.bids.append(bid)

                print("Bid placed successfully")

                return

        print("Product not found. Cannot place bid.")


    def add_review(self, reviewid, retid, farmid, rating):

        review = Review(reviewid, retid, farmid, rating)

        self.reviews.append(review)

        print("Review added successfully")


    def create_support_ticket(self, ticketid, userid, message):

        ticket = SupportTicket(ticketid, userid, message)

        self.support_tickets.append(ticket)

        print("Support ticket created successfully")


    def show_farmers(self):

        if len(self.farmers) == 0:
            print("No farmers registered")
            return

        for farmer in self.farmers:
            farmer.display_farmer()


    def show_retailers(self):

        if len(self.retailers) == 0:
            print("No retailers registered")
            return

        for retailer in self.retailers:
            retailer.display_retailer()


    def show_products(self):

        if len(self.products) == 0:
            print("No products available")
            return
        for product in self.products:
            product.display_product()
    def finalize_auction(self, product_id):
        related_bids = []
        for bid in self.bids:
            if bid.prodid == product_id:
                related_bids.append(bid)
        if len(related_bids) == 0:
            print("No bids found for this product")
            return
        highest_bid = related_bids[0]
        for bid in related_bids:
            if bid.amount > highest_bid.amount:
                highest_bid = bid
        print("Auction Winner Retailer ID:", highest_bid.retid)
        print("Winning Amount:", highest_bid.amount)
        self.delete_product(product_id)
    def delete_product(self, product_id):
        for product in self.products:
            if product.prodid == product_id:
                self.products.remove(product)
                print("Product removed after auction")
                return
        print("Product not found")