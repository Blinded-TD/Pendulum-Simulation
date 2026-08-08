import numpy as np
import pygame as pg
import scipy
import sympy

#SCENE INITIALIZATION
pg.init()
screen = pg.display.set_mode((640,640))
clock = pg.time.Clock()
running = True
dt = 0

#constants
shoot_ball = False
g = 500
air_resistance = 0.8

#Inital Velocity
v0_mag = 500   # pixels/sec
v0_angle = -np.pi/3 #radians 
v0 = np.array([v0_mag, v0_angle]) #(Magnitude , Angel)

#POSITIONS
max_height_found = False
max_height = 0
x0 = 10
y0 = 100
x1 = 10
y1 = 100
x2 = 10
y2 = 100
ball_pos = np.array([[x0],
                    [y0]])
#VELOCITIES

#ball 0
x_velocity = v0_mag*np.cos(v0_angle)
y_velocity = v0_mag*np.sin(v0_angle)

#ball 1
x_velocity1 = v0_mag*np.cos(v0_angle)
y_velocity1 = v0_mag*np.sin(v0_angle)

#ball 2
x_velocity2 = v0_mag*np.cos(v0_angle)
y_velocity2 = v0_mag*np.sin(v0_angle)

while running == True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        if event.type == pg.MOUSEBUTTONDOWN:
            if event.button == 1:
                shoot_ball = True
    #ball shooting
    if shoot_ball == True:

        #ball 1
        y0_old = y0
        x0 += v0_mag*np.cos(v0_angle) * dt #no air resistance 
        y_velocity += g*dt
        y0 +=  y_velocity*dt               #no air resistance

        #ball 2 
        x_velocity1 += -air_resistance*x_velocity1*dt #horitzontal air resistance 
        x1 += x_velocity1 * dt
        y_velocity1 += g*dt
        y1 +=  y_velocity1*dt

        #ball 3
        x_velocity2 += -air_resistance*x_velocity2*dt
        x2 += x_velocity2 * dt
        y_velocity2 += g*dt - air_resistance*y_velocity2*dt
        y2 +=  y_velocity2*dt

        #finding max height
        if not max_height_found and y0_old < y0:
            max_height = y0_old
            max_height_found = True
    pg.draw.line(screen, 'white',(0,max_height-5),(screen.get_width(),max_height-5),2)
    pg.draw.circle(screen,'blue',(x0,y0),5)
    pg.draw.circle(screen,'red',(x1,y1),5)
    pg.draw.circle(screen,'green',(x2,y2),5)
    pg.display.flip()
    
    dt = clock.tick(160)/1000
pg.quit()