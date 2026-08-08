import numpy as np
import pygame as pg

#scene init
pg.init()
screen = pg.display.set_mode((640,640))
clock = pg.time.Clock()
running = True
sim_state = False
origin = pg.Vector2(screen.get_width()/2,screen.get_height()/2 - 100)

#RK4 calculations 
#physics constants
g = 2000 #gravitational acceleration
L = 200 #length of rope 
m = 50 #mass of ball
c = np.sqrt(4*m*g*L/2) #dampening constant
#set up for rk4
theta0 = 0
dtheta0 = 0
#inital start for loop
init_1 = theta0
init_2 = dtheta0

#ball starting parameters
ballx = origin.x + L*np.sin(theta0)
bally = origin.y + L*np.cos(theta0)
ball_pos = pg.Vector2(ballx,bally)

#pulling force setup
Pull = 0
Pull_pos = pg.Vector2(0,0)
pull_angle = 0
while running == True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.MOUSEBUTTONUP:
          if event.button == 3:
            Pull = 0
        if event.type == pg.MOUSEBUTTONDOWN:

         if event.button == 3:
          Pull = 100000
          Pull_pos = event.pos
         if event.button == 1:
          sim_state = True
    screen.fill('black')



    dt = clock.tick(240)/1000 #time step in seconds 
    if Pull > 0:
     dif_vec = pg.Vector2(Pull_pos - ball_pos)
     pull_angle = np.arctan2(dif_vec.y,dif_vec.x)

    #ball updating cords 
    if sim_state:
        #calcuting values for k and r
     k1 = dt*(init_2) 
     r1 = dt*(-g/L * np.sin(init_1) + Pull*np.sin(pull_angle + np.pi/2 - (init_1))/(m*L) - c/(m*L)*init_2)
     k2 = dt*(init_2 + r1/2)
     r2 = dt*(-g/L * np.sin(init_1 + k1/2) + Pull*np.sin(pull_angle + np.pi/2 - (init_1 + k1/2))/(m*L) - c/(m*L)*(init_2+r1/2))
     k3 = dt*(init_2 + r2/2)
     r3 = dt*(-g/L * np.sin(init_1+k2/2) + Pull*np.sin(pull_angle + np.pi/2 - (init_1 + k2/2))/(m*L) - c/(m*L)*(init_2+r2/2))
     k4 = dt*(init_2 + r3)
     r4 = dt*(-g/L * np.sin(init_1 + k3) + Pull*np.sin(pull_angle + np.pi/2 - (init_1 + k3))/(m*L) - c/(m*L)*(init_2 + r3))

        #resetting inital values
     init_1 = init_1 + (k1 + 2*k2 + 2*k3 + k4)/6  
     init_2 = init_2 + (r1 + 2*r2 + 2*r3 + r4)/6
           #setting new cords 
     ballx = origin.x + L*np.sin(init_1)
     bally = origin.y + L*np.cos(init_1)
     ball_pos = pg.Vector2(ballx,bally)

    #draw rod and ball
    ball = pg.draw.circle(screen,'blue',ball_pos,20)
    rod = pg.draw.line(screen,'white',origin,ball_pos,5)
 
    #pull vector
    pg.draw.line(screen,'orange',
                 ball_pos,
                 (ball_pos.x + 30*Pull*np.cos(pull_angle), #x pull vector
                  ball_pos.y + 30*Pull*np.sin(pull_angle))) #y pull vector

    #velocity vector
    rod_world_angle = np.arctan2((ball_pos.y - origin.y),(ball_pos.x - origin.x))
    pg.draw.line(screen,'yellow',ball_pos,
                 (ball_pos.x + 30*init_2*np.cos(rod_world_angle - np.pi/2), #x velocity vector componet
                  ball_pos.y + 30*init_2*np.sin(rod_world_angle - np.pi/2)),5) #y velocity vector componet
        
    pg.display.flip()          
pg.quit()