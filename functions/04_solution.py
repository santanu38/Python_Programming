import math

def circle_stats(radius):
    area=math.pi*radius**2
    circumference=2*math.pi*radius
    return area,circumference

print(circle_stats(3))
a,c=circle_stats(3)
print(a,c)
print(round(a,2),round(c,2))

