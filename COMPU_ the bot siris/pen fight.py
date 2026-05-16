import random
import math
import turtle

 
screen = turtle.Screen()
screen.setup(width=500, height=500)
screen.tracer(3)  

t_user = turtle.Turtle()
t_bot = turtle.Turtle()

def setup_turtles():
    for t in [t_user, t_bot]:#pengulo aka hoche 
        t.hideturtle()
        t.penup()#akashurur
        t.width(5)  #thisness 5 i thak

setup_turtles()

class Enngine:
    def get_direction(self, hit_degree):
        # direction randiuns e bar kora hoche
        move_angle_rad = math.radians(hit_degree)

        # direction x bora bor 
        step_x = math.cos(move_angle_rad)
        # directiom y borabor 
        step_y = math.sin(move_angle_rad)
        return step_x, step_y, move_angle_rad
   
    def check_collision(self, pen1, pen2):
        for cell1 in pen1["cells"]:
            for cell2 in pen2["cells"]:
                if math.dist(cell1, cell2) < 0.8:
                    return True
        return False

    def transfer_energy(self, current_power, hit_degree, moving_pen, target_pen):
        other_p = current_power * 0.5
        self_p = current_power * 0.1
        
        impact_m, impact_t = None, None
        min_d = 999
        for m in moving_pen["cells"]:
            for t in target_pen["cells"]:
                d = math.dist(m, t)
                if d < min_d:
                    min_d, impact_m, impact_t = d, m, t

        t_ang = math.degrees(math.atan2(impact_t[1]-impact_m[1], impact_t[0]-impact_m[0]))
        
        s_ang = (target_pen["angle"] - hit_degree) % 360
        
         #pen gulo ke khanik sora nio hoche recursinneroor na se jate mane bar br dhakka khaoya era te 
        target_pen["pivot"][0] += math.cos(math.radians(t_ang)) * 1.1
        target_pen["pivot"][1] += math.sin(math.radians(t_ang)) * 1.1
        update_pen_body(target_pen)

        if other_p > 0.5:
            self.move(target_pen, t_ang, other_p, 3, moving_pen)
        
        return self_p, s_ang
        
    def move(self, moving_pen, hit_degree, power, click_pos, other_pen):
         #power alpo thakle alpo recursion 
        if power < 0.2:
            return

        step_x, step_y, move_angle_rad = self.get_direction(hit_degree)
        rotation_speed = (click_pos - 3) * 15 # rotation hobe #3 dile soja jabe 1 dile ulto ghurbe
        
        while power > 0: # move kore  ekhane dekha choche bare beriyr jache ki na penta 
            temp_x = moving_pen["pivot"][0] + step_x
            temp_y = moving_pen["pivot"][1] + step_y 
            temp_angle = moving_pen["angle"] + rotation_speed
            
            if not (0 <= temp_x <= 19 and 0 <= temp_y <= 19):
                print("out of table ")
                break
            
            # colision cheek  
            if self.check_collision(moving_pen, other_pen) == True:
                # ekahntheke to movement transfer korte hobe
                power, hit_degree = self.transfer_energy(power, hit_degree, moving_pen, other_pen)
                step_x, step_y, _ = self.get_direction(hit_degree)
                continue
            
            # jodi thitaha  thkae
            moving_pen["pivot"][0] = temp_x # finaly oi jaygay bosano hoche oi pen ta ke 
            moving_pen["pivot"][1] = temp_y
            moving_pen["angle"] = temp_angle
            update_pen_body(moving_pen)
            power -= 1
            
            #nutun kore scren e pos dekhanor jono bar bar update kore jate prottek move e
            draw_display(user_pen, bot_pen)

user_pen = { # user er pen define 
    "pivot": [4.0, 10.0],
    "angle": 0.0,
    "cells": [],
    "symbol": "U"
}
bot_pen = { # bot er pen define
    "pivot": [15.0, 10.0],
    "angle": 180.0, 
    "cells": [],
    "symbol": "B"
}

def update_pen_body(pen_struct):
    x, y = pen_struct["pivot"] # pivot er stanako tule niche 
    angle_rad = math.radians(pen_struct["angle"])
    c = []
    for i in range(-2, 3): # pivot er man theke baki pos gulo banache 
        x1 = x + (i * math.cos(angle_rad)) # pivot holo 0 
        y1 = y + (i * math.sin(angle_rad)) # sei anujai baki set holo -2,-1,0,1,2 
        c.append([x1, y1])
    pen_struct["cells"] = c

def draw_display(user_pen, bot_pen):
    t_user.clear()
    t_bot.clear()
    
    # ইউজার পেন আঁকা
    draw_single_pen(t_user, user_pen, "blue")
    # বট পেন আঁকা
    draw_single_pen(t_bot, bot_pen, "red")
    
    screen.update()

def draw_single_pen(t_obj, pen_data, color):
     #table ta banano hoche 20*20 mape 
    cells = pen_data["cells"]
    if not cells: return
    
    t_obj.color(color)#color deoya hoche alda korar jono 
    
    #penermatha ta sorano holo
    start_x = (cells[0][0] - 10) * 20
    start_y = (cells[0][1] - 10) * -20  #y ta sortano holo
    
    t_obj.goto(start_x, start_y)
    t_obj.pendown()
    
     #baki pen banano  holo
    end_x = (cells[-1][0] - 10) * 20
    end_y = (cells[-1][1] - 10) * -20
    
    t_obj.goto(end_x, end_y)
    t_obj.penup()

def slepp(i): # slepp korar logic pen
    r = random.uniform(-1, 1.5) # slipness ke  randome r dhorchi 
    i = round(i + r)
    return i # asol pwoer koto ta thik kora hoche 

def game_input():
    while True:
        try:
            hit_degree = int(input("ENTER angle: "))
            power = int(input("power (1-7): "))
            if power < 1 or power > 7: # full power 7 
                print("power is out of range")
                raise ValueError
            click_pos = int(input("enter click pos (1-5): "))
            if 1 <= click_pos <= 5:
                pass
            else:
                raise ValueError
            break
        except ValueError:
            print("try again")

    return hit_degree, slepp(power), click_pos

def start_game():
    engine = Enngine()
    update_pen_body(user_pen)
    update_pen_body(bot_pen)
    
    print("=== WELCOME TO PEN FIGHT ===")
    
    while True:
        draw_display(user_pen, bot_pen)
        
        print("\n--- YOUR TURN ---")
        hit_deg, pwr, clk = game_input()
        engine.move(user_pen, hit_deg, pwr, clk, bot_pen)
        
        if not (0 <= bot_pen["pivot"][0] <= 19 and 0 <= bot_pen["pivot"][1] <= 19):
            draw_display(user_pen, bot_pen)
            print("!!! CONGRATULATIONS !!! BOT IS OUT. YOU WIN!")
            break

        print("\n--- BOT'S TURN ---")
        bot_deg = random.randint(0, 360) 
        bot_pwr = random.randint(3, 6)
        engine.move(bot_pen, bot_deg, bot_pwr, 3, user_pen)
        
        if not (0 <= user_pen["pivot"][0] <= 19 and 0 <= user_pen["pivot"][1] <= 19):
            draw_display(user_pen, bot_pen)
            print("--- GAME OVER --- YOU FELL OFF THE TABLE. BOT WINS!")
            break

start_game()
