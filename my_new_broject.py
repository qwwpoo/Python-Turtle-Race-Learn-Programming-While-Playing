from turtle import Turtle, Screen
import random

window = Screen()
sam = Turtle()
cat = Turtle()
dog = Turtle()

def start_race():
 # بدل clearscreen نعيد تهيئة كل شيء
 window.bgcolor('black')
 window.title('welcome in game turtle')
 window.setup(1200, 600)
 # اعادة تهيئة السلاحف
 global sam, cat, dog
 sam = Turtle()
 cat = Turtle()
 dog = Turtle()

 sam.shape('turtle')
 cat.shape('turtle')
 dog.shape('turtle')
 sam.color('blue')
 cat.color('red')
 dog.color('green')

 draw_finish_line()
 set_starting_positions()
 win = False
 flag = 590

 ask = window.textinput('welcome', "enter your guess turtle red,blue,green\nاحزر من يفوز احمر ازرق اخضر")   

 while True:
  sam.forward(random.randint(10, 60))
  cat.forward(random.randint(10, 60))
  dog.forward(random.randint(10, 60))

  x_sam, y_sam = sam.position()
  x_cat, y_cat = cat.position()
  x_dog, y_dog = dog.position()

        # نحدد الفائز داخل الحلقة مباشرة
  if x_sam > flag or x_cat > flag or x_dog > flag:
   if (ask.lower() in ['blue', 'ازرق']) and x_sam > flag:
     win = True
   elif (ask.lower() in ['red', 'احمر']) and x_cat > flag:
     win = True
   elif (ask.lower() in ['green', 'اخضر']) and x_dog > flag:
     win = True
   break

 if win:
  win_screen()
 else:
  lose_screen()

def win_screen():
 window.clearscreen()
 window.bgcolor('beige')
 winner = Turtle()
 winner.hideturtle()
 winner.penup()
 winner.goto(0, 0)
 winner.write('you win\n انت الفائز', font=('arial', 30, 'bold'), align='center')


def lose_screen():
 window.clearscreen()
 window.bgcolor('pink')
 loser = Turtle()  
 loser.hideturtle()
 loser.penup()
 loser.goto(0, 0)
 loser.write('you loze\n لقد خسرت', font=('arial', 30, 'bold'), align='center')


def draw_finish_line():
 B = [cat, dog, sam] 
 cho = random.choice(B)
 cho.penup()
 cho.goto(600, 0)
 cho.left(90)
 cho.pendown()
 cho.forward(300)
 cho.left(180)
 cho.forward(600)
 cho.right(270) 

def set_starting_positions(): 
 sam.penup()
 cat.penup()
 dog.penup()
 sam.goto(-640, 0)
 cat.goto(-640, 200)
 dog.goto(-640, -200)


def play_again():
  while True:
    ya = window.textinput('welcome', "do you want play pass (yes) or pass enter to exit\nلبدا العبة اكتب نعم او اضغط انتر للخروج")
    if ya is not None and ya.lower() in ['yes', 'نعم']:
      start_race()
    else:
     break

play_again()
window.exitonclick()
