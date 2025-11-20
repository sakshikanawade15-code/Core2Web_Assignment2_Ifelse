#Q.2
angle1= int(input("enter first angle:"))
angle2= int(input("enter second angle:"))
angle3= int(input("enter third angle:"))
if angle1 + angle2 + angle3 == 180 and (angle1==90 or angle2==90 or angle3==90):
    print("it is right angle triangle")
else:
    print("it is not right angle triangle")