# Hotel Management
# Create a class Hotel with the following private attributes.
# Attribute	Data type
# hotelId	int
# hotelName	String
# dateOfBooking	String
# noOfRoomsBooked	int
# wifiFacility	String
# totalBill	double
# Write appropriate getters, setters and a parameterized constructor.

# Create a class Solution and implement the following two static methods.
# 1. noOfRoomsBookedInGivenMonth(Hotel[] hotels, String month)
# This method takes an array of Hotel objects and a month.
# - Extract the month from dateOfBooking.
# - The date format is dd-mon-yyyy, for example 01-Jan-2022.
# - Find all bookings belonging to the given month (case-insensitive).
# - Return the total number of rooms booked in that month.
# - If no rooms were booked, return 0.
# 2. searchHotelByWifiOption(Hotel[] hotels, String wifiFacility)
# This method takes an array of Hotel objects and a WiFi option.
# - Find hotels whose WiFi facility matches the given option (case-insensitive).
# - Find the hotel with the second-highest totalBill among the matching hotels.
# - Return that Hotel object.
# - If no matching hotel exists, return None.
# Additional conditions
# - No two Hotel objects have the same hotelId.
# - No two Hotel objects have the same totalBill.
# - The array contains either at least two hotels with the specified WiFi option or none.



class Hotel:
    def __init__(self, hotelId, hotelName, dateOfBooking, noOfRoomsBooked, wifiFacility, totalBill):
        self.__hotelId = hotelId
        self.__hotelName = hotelName
        self.__dateOfBooking= dateOfBooking
        self.__noOfRoomsBooked = noOfRoomsBooked
        self.__wifiFacility = wifiFacility
        self.__totalBill = totalBill

    @property
    def hotelId(self):
        return self.__hotelId

    @hotelId.setter
    def hotelId(self,value):
        self.__hotelId= value

    @property
    def hotelName(self):
        return self.__hotelName

    @hotelName.setter
    def hotelName(self,value):
        self.__hotelName = value

    @property
    def dateOfBooking(self):
        return self.__dateOfBooking

    @dateOfBooking.setter
    def dateOfBooking(self,value):
        self.__dateOfBooking= value

    @property
    def noOfRoomsBooked(self):
        return self.__noOfRoomsBooked
    
    @noOfRoomsBooked.setter
    def noOfRoomsBooked(self,value):
        self.__noOfRoomsBooked= value

    @property
    def wifiFacility(self):
        return self.__wifiFacility

    @wifiFacility.setter
    def wifiFacility(self,value):
        self.__wifiFacility= value

    @property
    def totalBill(self):
        return self.__totalBill
    
    @totalBill.setter
    def totalBill(self,value):
        self.__totalBill= value

class Solution:

    @staticmethod
    def noOfRoomsBookedInGivenMonth(hotels,month):
        total = 0
        for hotel in hotels:
            date = hotel.dateOfBooking
            parts = date.split("-")
            if parts[1].lower()==month.lower():
                total += hotel.noOfRoomsBooked
        return total

    @staticmethod
    def searchHotelByWifiOption(hotels,wifiOption):
        options=[]
        for hotel in hotels:
            if hotel.wifiFacility.lower() == wifiOption.lower():
                options.append(hotel)
        
        options.sort(key = lambda hotel: hotel.totalBill , reverse= True)

        if len(options) < 2:
            return None
        else:
            return options[1]




if __name__ == "__main__":
    hotels=[]

    for i in range(4):
        hid = int(input())
        name= input()
        date= input()
        roomsBooked=int(input())
        wifi = input()
        bill = float(input())

        hotel = Hotel(hid,name,date,roomsBooked,wifi,bill)
        hotels.append(hotel)

    month = input()
    wifiOption = input()


    count = Solution.noOfRoomsBookedInGivenMonth(hotels, month)

    if count <= 0:
        print("No rooms booked in the given month")
    else:
        print(count)

    result = Solution.searchHotelByWifiOption(hotels, wifiOption)

    if result is None:
        print("No such option available")
    else:
        print(result.hotelId)


