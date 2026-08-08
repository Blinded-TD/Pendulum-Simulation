import numpy as np
import pygame as pg

#scene init
pg.init()
screen = pg.display.set_mode((640,640))
clock = pg.time.Clock()
running = True
sim_state = False
origin = pg.Vector2(screen.get_width()/2,screen.get_height()/2 - 100)
tick = 0

#RK4 calculations 
#physics constants
g = 2000 #gravitational acceleration
L = 200 #length of rope 
m = 50 #mass of ball
c = np.sqrt(4*m*g*L) #dampening constant

#set up for rk4
theta0 = np.pi
dtheta0 = 10
start_time = 0
end_time = 30
h = 0.017/4
calculated_y_values = []
calculated_dy_values = []
time_steps = []
#inital start for loop
init_1 = theta0
init_2 = dtheta0
current_time = start_time
#loop fir rk4
for i in range(int((end_time - start_time)/h)):
    k1 = h*(init_2) #calcuting values for rk4 steps
    r1 = h*(-g/L * np.sin(init_1) - c/(m*L)*init_2)
    k2 = h*(init_2 + r1/2)
    r2 = h*(-g/L * np.sin(init_1 + k1/2) - c/(m*L)*(init_2+r1/2))
    k3 = h*(init_2 + r2/2)
    r3 = h*(-g/L * np.sin(init_1+k2/2) - c/(m*L)*(init_2+r2/2))
    k4 = h*(init_2 + r3)
    r4 = h*(-g/L * np.sin(init_1 + k3) - c/(m*L)*(init_2 + r3))

    y_next = init_1 + (k1 + 2*k2 + 2*k3 + k4)/6 # getting theta value 
    dy_next = init_2 + (r1 + 2*r2 + 2*r3 + r4)/6 # getting next velocity value 
    current_time += h

    calculated_y_values.append(y_next) #storing calculated y values 
    calculated_dy_values.append(dy_next)
    time_steps.append(current_time)
    init_1 = y_next #reinitalizing loop 
    init_2 = dy_next

#color values 
dtheta_max = max(calculated_dy_values)
color_scalar = np.sqrt(360**2/2)/dtheta_max
#ball starting parameters
ballx = origin.x + L*np.sin(theta0)
bally = origin.y + L*np.cos(theta0)
ball_pos = pg.Vector2(ballx,bally)

while running == True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.MOUSEBUTTONDOWN:
                    if event.button == 1:
                        sim_state = True
    screen.fill('black')

    #ball updating cords 
    if sim_state:
         ballx = origin.x + L*np.sin(calculated_y_values[tick])
         bally = origin.y + L*np.cos(calculated_y_values[tick])
         ball_pos = pg.Vector2(ballx,bally)

    #draw rod and ball
    ball = pg.draw.circle(screen,'blue',ball_pos,20)
    rod = pg.draw.line(screen,'white',origin,ball_pos,5)
 
    #velocity vector
    rod_world_angle = np.arctan2((ball_pos.y - origin.y),(ball_pos.x - origin.x))
    print(max(1,int(255-np.abs(color_scalar*calculated_dy_values[tick]))),int(min(255,np.abs(color_scalar*calculated_dy_values[tick]))))
    pg.draw.line(screen,
                  (max(1,int(255-np.abs(color_scalar*calculated_dy_values[tick]))), #red color function
                   min(255,int(np.abs(color_scalar*calculated_dy_values[tick]))),0 ), #green color function
                  ball_pos,(ball_pos.x + 30*calculated_dy_values[tick]*np.cos(rod_world_angle - np.pi/2), #x velocity vector componet
                  ball_pos.y + 30*calculated_dy_values[tick]*np.sin(rod_world_angle - np.pi/2)),5) #y velocity vector componet
        
    #time tick
    if sim_state:
     tick += 1
    pg.display.flip()          
    clock.tick(240)
pg.quit()