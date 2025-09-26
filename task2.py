import math

def circle_area(radius):
  area = math.pi * math.pow(radius, 2)
  return area

def circle_circumference(radius):
  circumference = 2 * math.pi * radius
  return circumference

def geometry_report(radius):
  print(f'Circle with radius {radius}:')
  print(f'Area: {circle_area(radius)}')
  print(f'Circumference: {circle_circumference(radius)}')

radius = int(input('Please enter a radius: '))
geometry_report(radius)