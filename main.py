from view import AuctionView
def main():
    view = AuctionView()
    while True:
        view.show_menu()
        choice = int(input("Enter ur choice: "))
        if choice == 1:
            view.register_farmer_view()
        elif choice == 2:
            view.register_retailer_view()
        elif choice == 3:
            view.add_product_view()
        elif choice == 4:
            view.place_bid_view()
        elif choice == 5:
            view.add_review_view()
        elif choice == 6:
            view.support_ticket_view()
        elif choice == 7:
            view.show_farmers_view()
        elif choice == 8:
            view.show_retailers_view()
        elif choice == 9:
            view.show_products_view()
        elif choice == 10:
            view.finalize_auction_view()
        elif choice == 11:
            print("Exiting program...")
            break
        else:
            print("Invalid choice")
if __name__ == "__main__":
    main()
