'''import math
radius=float(input("Radius in metres: "))
area=math.pi*radius**2
print(f"Area: {area:.2f} m2 ")
fence=2*math.pi*radius
print(f"Fence: {fence:.2f} m ")
pieces=math.ceil(fence)
print(f"Fence pieces to buy: {pieces} ")'''





import math
radius=float(input("Radius in metres: "))
area=math.pi*radius**2
print(f"Area: {round(area, 2)} m2 ")
fence=2*math.pi*radius
print(f"Fence: {round(fence, 2)} m ")
pieces=math.ceil(fence)
print(f"Fence pieces to buy: {pieces} ")





