class Farmer:

    def __init__(self, userid, name, phone, place):

        self.userid = userid
        self.name = name
        self.phone = phone
        self.place = place


    def display_farmer(self):

        print("Farmer ID:", self.userid)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Place:", self.place)
        print("----------------------")


class Retailer:

    def __init__(self, userid, name, phone, place):

        self.userid = userid
        self.name = name
        self.phone = phone
        self.place = place


    def display_retailer(self):

        print("Retailer ID:", self.userid)
        print("Name:", self.name)
        print("Phone:", self.phone)
        print("Place:", self.place)
        print("----------------------")


class Product:

    def __init__(self, prodid, prodname, farmid):

        self.prodid = prodid
        self.prodname = prodname
        self.farmid = farmid


    def display_product(self):

        print("Product ID:", self.prodid)
        print("Product Name:", self.prodname)
        print("Farmer ID:", self.farmid)
        print("----------------------")


class Bid:

    def __init__(self, bidid, prodid, retid, amount):

        self.bidid = bidid
        self.prodid = prodid
        self.retid = retid
        self.amount = amount


class Review:

    def __init__(self, reviewid, retid, farmid, rating):

        self.reviewid = reviewid
        self.retid = retid
        self.farmid = farmid
        self.rating = rating


class SupportTicket:

    def __init__(self, ticketid, userid, message):

        self.ticketid = ticketid
        self.userid = userid
        self.message = message