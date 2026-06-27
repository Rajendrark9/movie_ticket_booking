import qrcode
from email.message import EmailMessage
import smtplib
class Movie:
    def __init__(self):
        self.seats=[1,2,3,4,5,6,7,8,9,10]
        self.price=50
        self.l=[]
        print("available seats:",self.seats)
    def user(self):
        selection=int(input("how many tickets you want to Book:"))
        for i in range(selection):
            seat=int(input("select seats:"))
            if seat in self.seats:
                self.seats.remove(seat)
                self.l.append(seat)
                
            else:
                print("invalid seat number")
                return False
        return True
    def user_datails(self):
      self.name=input("enter name:")
      self.age=input("enter age:")
      self.email=input("Enter your Email:")
    def cart(self):
        print("------Booking Details-------")
        print("Name:",self.name)
        print("Seat No:",self.l)
        print("Total Amount:",len(self.l)*self.price)
        print("Payment Done")
        print("booking completed")
    def qr(self):
        data=f"""
        --------Movie Tickets--------
            Name:{self.name}
            email:{self.email}
            seat No:{self.l}
            Total Amount Payed:{len(self.l)*self.price}
            Time:6:30pm
        """
        img=qrcode.make(data)
        img.save("ticket.png")
        print("qrcode generated sucessfully..")
m=Movie()
while True:
    while not m.user():
        pass
    m.user_datails()
    m.cart()
    m.qr()
    break
