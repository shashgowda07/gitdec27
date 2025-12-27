import symbol
x,y=symbols('x y')
I=integrate((x**2-y**2),(y,0,x),(x,0,1))
print('the value of above equatin is =',I)
