# class Coordinate(object):
#     """ A coordinate made up of an x and y value """
#     def __init__(self, x, y):
#         self.x = x
#         self.y = y
#     def distance(self, other):
#         """ Returns euclidean dist between two Coord obj """
#         x_diff_sqr = (self.x - other.x) ** 2
#         y_diff_sqr = (self.y - other.y) ** 2
#         return (x_diff_sqr + y_diff_sqr) ** 0.5

# class Circle(object):
#     def __init__(self, center, radius):
#         assert (type(center) == Coordinate) and (type(radius) == int), 'ValueError'
#         self.center = center
#         self.radius = radius
#     def is_inside(self, point):
#         """ Returns True if point is in self, False otherwise """
#         return point.distance(self.center) < self.radius

# center = Coordinate(2, 2)
# my_circle = Circle(center, 2)
# p = Coordinate(1,1)
# print(my_circle.is_inside(p))



# class SimpleFraction(object):
#     def __init__(self, n, d):
#         self.num = n
#         self.denom = d
#     def times(self, oth):
#         top = self.num * oth.num
#         bottom = self.denom * oth.denom
#         return top / bottom
#     def plus(self, oth):
#         top = self.num * oth.denom + oth.num * self.denom
#         bottom = self.denom * oth.denom
#         return top / bottom
#     def get_inverse(self):
#         """ Returns a float representing 1/self """
#         top = self.denom
#         bottom = self.num
#         return top / bottom
#     def invert(self):
#         """ Sets self's num to denom and vice versa.
#         Returns None. """
#         self.denom, self.num = self.num, self.denom
    
# # f1 = SimpleFraction(3, 4)
# # f2 = SimpleFraction(1, 4)
# # print(f1.num)
# # print(f1.denom)
# # print(f1.plus(f2))
# # print(f1.times(f2))

# f1 = SimpleFraction(3,4)
# print(f1.get_inverse()) # prints 1.33333333 (note this one returns value)
# f1.invert() # acts on data attributes internally, no return
# print(f1.num, f1.denom) # prints 4 3

# print(type(f1) == SimpleFraction)



class Fraction(object):
    def __init__(self, n, d):
        self.num = n
        self.denom = d
    def __str__(self):
        if self.denom == 1:
            return str(self.num)
        else:
            return str(self.num) + '/' + str(self.denom)
        # return str(self.num) + '/' + str(self.denom)
    def __float__(self):
        return self.num / self.denom
    def __mul__(self, oth):
        top = self.num * oth.num
        bottom = self.denom * oth.denom
        return Fraction(top, bottom) # 以便在整个操作过程中保证变量都是Fraction类型
    def reduce(self):
        def gcd(n, d):
            while d != 0:
                (n , d) = (d, n % d)
            return n
        if self.denom == 0:
            return None
        # elif self.denom == 1:
        #     return self.num
        else:
            greatest_common_divisor = gcd(self.num, self.denom)
            top = int(self.num / greatest_common_divisor)
            bottom = int(self.denom / greatest_common_divisor)
            return Fraction(top, bottom)

# f1 = Fraction(3, 4)
# f2 = Fraction(1, 4)
# f3 = Fraction(5, 1)
# print(f1)
# print(f2)
# print(f3)

# a = Fraction(1,4)
# b = Fraction(3,1)
# print(a) # prints 1/4
# print(b) # prints 3

# a = Fraction(1,4)
# b = Fraction(3,4)
# print(a)
# c = a * b
# print(c)

# c = a * b
# print(c)
# print(float(c))
# print(c.__float__())

# a = Fraction(4,1)
# b = Fraction(3,9)
# ar = a.reduce()
# br = b.reduce()
# print(ar, type(ar))
# print(br, type(br))

# f1 = Fraction(5,1)
# print(f1.reduce()) # prints 5/1 not 5

