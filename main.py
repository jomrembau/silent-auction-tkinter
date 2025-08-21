from tkinter import *
import tkinter as tk

bid_dictionary = {}
highest_bidder = ""

def compare_bid():
    global  bid_dictionary,highest_bidder
    highest_bid= 0
    for value in bid_dictionary:
        if bid_dictionary[value] > highest_bid:
            highest_bid = bid_dictionary[value]
            highest_bidder = value

    warning_label2.config(text= f"The winning bid of ${highest_bid} goes to {highest_bidder}.")
    bid_dictionary = {}

def delete_entries():
    name_entry.delete(0, 'end')
    bid_entry.delete(0, 'end')

def clear_label():
    warning_label2.config(text="")

def get_entries():
    global bid_dictionary
    bidder_name = name_entry.get().lower()
    bidder_bid = bid_entry.get()

    if bidder_name in bid_dictionary:
        warning_label1.config(text="⚠️ Name already taken. Please choose a different name. ⚠️")
        return

    if not bidder_name.isalpha() or not bidder_bid.isnumeric():
        warning_label1.config(text="⚠️ Warning: Name must contain letters only. ⚠️")
        warning_label2.config(text="⚠️ Warning: Only whole numeric values are accepted. ⚠️")
    else:
        bid_dictionary[bidder_name] = int(bidder_bid)
        delete_entries()
        print(bid_dictionary)
        warning_label1.config(text="")
        warning_label2.config(text="Bid placed successfully.")
        name_entry.focus_set()
        win.after(2000, clear_label)

win = tk.Tk()
win.title("Silent Auction")
win.geometry("800x600")
win.config(bg="black")

win.grid_columnconfigure(0, weight=1)
win.grid_columnconfigure(1, weight=1)

main_title = Label(text="Bids are anonymous and private.", font=("Courier New", 25,"bold"), bg="black", fg= "white")
main_title.grid(row=0, column=0, columnspan=2, sticky="n", pady=20)

name_label = Label(text="Enter your name: ", font=("Courier New", 12), bg="black", fg= "white")
name_label.grid(row=1, column=0, sticky="e", pady=20)

name_entry = Entry(font=("Courier New", 12), bg="silver", fg= "black", justify="center")
name_entry.grid(row=1, column=1, sticky="w", pady=20)
name_entry.focus_set()

warning_label1 = Label(font=("Courier New", 13), bg="black", fg= "yellow")
warning_label1.grid(row=2, column=0, columnspan=2, pady=5)

bid_label = Label(text="Enter your bid: $ ", font=("Courier New", 12), bg="black", fg= "white")
bid_label.grid(row=3, column=0, sticky="e", pady=20)

bid_entry = Entry(font=("Courier New", 12), bg="silver", fg= "black", justify="center")
bid_entry.grid(row=3, column=1, sticky="w", pady=20)

warning_label2 = Label(font=("Courier New", 13), bg="black", fg= "yellow")
warning_label2.grid(row=5, column=0, columnspan=2, pady=5)

enter_details = Button(text="Submit Bid", font=("Courier New", 12), bg="black", fg= "green", justify="center", command=get_entries )
enter_details.grid(row=6, column=0, pady=20, columnspan = 2)

end_bidding = Button(text="End Bid", font=("Courier New", 12), bg="black", fg= "red", justify="center", command=compare_bid )
end_bidding.grid(row=7, column=0, columnspan = 2, pady=20)

win.mainloop()