# Question 2 - Laptop Management
#
# Create a Laptop class with private attributes laptopId (int), brand (str),
# osType (str), price (float) and rating (int). Provide a parameterized
# constructor, getters and setters.
#
# Implement two static methods in Solution. Both searches ignore case.
#
# 1. countOfLaptopsByBrand(laptops, brand)
#    Count laptops of the requested brand with a rating greater than 3.
#    Return 0 if none qualify.
#
# 2. searchLaptopByOsType(laptops, osType)
#    Return all matching Laptop objects in descending order of laptopId.
#    Return None if there are no matches.
#
# Input
# Read four laptops, one field per line, in the order listed above.
# Then read the brand and OS to search for on separate lines.
#
# Output
# Print the count if positive, otherwise print "The given brand is not available".
# Print each matching laptop's ID and rating on separate lines.
# If no OS matches, print "The given os is not available".

class Laptop:
    def __init__(self, laptopid, brand, osType, price, rating):
        self.__laptopid = laptopid
        self.__brand = brand
        self.__osType = osType
        self.__price = price
        self.__rating = rating

    def get_laptopid(self):
        return self.__laptopid

    def set_laptopid(self, laptopid):
        self.__laptopid = laptopid

    def get_brand(self):
        return self.__brand

    def set_brand(self, brand):
        self.__brand = brand

    def get_osType(self):
        return self.__osType

    def set_osType(self, osType):
        self.__osType = osType

    def get_price(self):
        return self.__price

    def set_price(self, price):
        self.__price = price

    def get_rating(self):
        return self.__rating

    def set_rating(self, rating):
        self.__rating = rating


class Solution:
    @staticmethod
    def countOfLaptopsByBrand(laptops, brand):
        count = 0
        for laptop in laptops:
            if (laptop.get_brand().lower() == brand.lower()
                    and laptop.get_rating() > 3):
                count += 1
        return count

    @staticmethod
    def searchLaptopByOsType(laptops, osType):
        matched = []
        for laptop in laptops:
            if laptop.get_osType().lower() == osType.lower():
                matched.append(laptop)

        matched.sort(key=lambda laptop: laptop.get_laptopid(), reverse=True)
        if len(matched) == 0:
            return None
        else:
            return matched


if __name__ == "__main__":
    laptops = []

    for i in range(4):
        lid = int(input())
        brand = input()
        os = input()
        price = float(input())
        rating = int(input())

        laptop = Laptop(lid, brand, os, price, rating)
        laptops.append(laptop)

    brand = input()
    os = input()

    count = Solution.countOfLaptopsByBrand(laptops, brand)
    if count == 0:
        print("The given brand is not available")
    else:
        print(count)

    lists = Solution.searchLaptopByOsType(laptops, os)
    if lists is None:
        print("The given os is not available")
    else:
        for laptop in lists:
            id = laptop.get_laptopid()
            rating = laptop.get_rating()
            print(id)
            print(rating)
