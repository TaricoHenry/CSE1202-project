#######################################################
## GAME NAME: Arc Attack Chronicles: CSE1202 Edition ##
#######################################################

#####################################################################
# REPO LINK: https://github.com/TaricoHenry/CSE1202-project
#####################################################################


################################################################
### COURSE INFO ###

#COURSE CODE: CSE1202
#COURSE TITLE: Mathematics and Statistics for Computer Science
#LECTURERS: Miss Alicia Grant and Sir Roland Daynauth
################################################################


########################
## GROUP MEMBERS
# Tarico Henry (1057554)
# Jaquiza Chase (1058084)
# Delon Porter(1059704)
########################



#######################
# GAME IDEA
# This is a game put together for the CSE1202 project, this game is a bullet focused game.
########################

######################
# GAMEPLAY LOOP
# The player has control of a cannon and then control the angle and power of the the cannon and tries to hit a target.
# Note: There are obstacles in between the cannon and the target


#########################
# CSE1202 TOPICS FEATURED IN THIS GAME
### Geometry and Trigonometry

## Measure of Angles – Radians and Degrees
# Trigonomertry - this is used get the fire power divided into the horizontal and vertial components
# vertical component:
# vx = power * cos(angle)
# vy = -power * sin(angle)

## Conversion between radians and degrees
# Note: The angle starts in degrees as that is easier to understand, however, due to the fact the the math library in python expects radians, the angles need to be converted to radians.


### Calculus
## Differentiability
# We need to calculate the movement over time. This is the rate of change of one thing in respect to another which is the core conecpt of differentiation
# The bullet from the cannon has three main component position, velocity and acceleration.
# The accelearation due to gravity changes the bulllet's vertical component on every frame in this gameplay loop
# x += vx * DeltaTime
# y += vy * DeltaTime
# We had to use delta time as the movement of the bullet relies on the change of time rather than change in frames. Using the number of frames rather than time is far harder and less reliable.



##########################
# HOW TO RUN THIS GAME
# 1. Open your terminal can cd  to game directory
# 2. Install all requirements via pip install requirements -r
# 3. Run the game via python main.py
# 4. Have the best time ever


# Setting up the imports for this project
import pygame # pygame library, this actually allows us to build the game without stressing about low level mappings
import math # math library so that we get access to all the cool math functions without having to re-invent the wheel for each one
import sys # sys library allows us access to input from the user




########################
### START OF CONFIGS ###
########################

# Config for the game window
# Each variable is self explanatory
WIDTH = 1280
HEIGHT = 720
FPS = 60
GROUND_HEIGHT = 70
GROUND_Y = HEIGHT - GROUND_HEIGHT
GRAVITY = 420
PLAY_AREA_RIGHT = 860

# Config for the limits of the cannon/cannon
# Each variable is self explanatory
MIN_ANGLE = 5
MAX_ANGLE = 85
MIN_POWER = 100
MAX_POWER = 600
ANGLE_CHANGE = 1
POWER_CHANGE = 10
HELPER_ANGLE_STEP = 2
HELPER_POWER_STEP = 10
HOLD_ANGLE_SPEED = 10
HOLD_POWER_SPEED = 100

# Config for the starting screen text
# Each variable is self explanatory
PROJECT_SUMMARY = "This is a game put together for the CSE1202 project, this game is a bullet focused game where trigonometry sets the fire anlges from the cannon and calculus moves the bullet over time to the target."
GROUP_MEMBERS = [
    "Tarico Henry (1057554)",
    "Jauiza Chase (1058084)",
    "Delon Porter (1059704)"
]

# Setup and Config of main colour themes for this game
SURFACE = (11, 19, 38)
SURFACE_LOWEST = (6, 14, 32)
SURFACE_LOW = (19, 27, 46)
SURFACE_CONTAINER = (23, 31, 51)
SURFACE_HIGH = (34, 42, 61)
SURFACE_HIGHEST = (45, 52, 73)
ON_SURFACE = (218, 226, 253)
ON_SURFACE_VARIANT = (200, 197, 208)
OUTLINE = (146, 143, 154)
OUTLINE_VARIANT = (71, 70, 79)
PRIMARY = (196, 193, 251)
PRIMARY_CONTAINER = (30, 27, 75)
SECONDARY = (93, 230, 255)
SECONDARY_CONTAINER = (0, 203, 230)
TERTIARY = (249, 189, 34)
TERTIARY_CONTAINER = (45, 31, 0)
ERROR = (255, 180, 171)
ERROR_CONTAINER = (147, 0, 10)

# Map the colour to simple readable names to avoid crazy confusion
# Had to refactor this as it got very confusing without simple name
SKY_BLUE = SURFACE
GROUND_GREEN = SURFACE_LOW
GROUND_DARK = SECONDARY
BLACK = SURFACE_LOWEST
WHITE = ON_SURFACE
DARK_BLUE = SECONDARY
GRAY = ON_SURFACE_VARIANT
LIGHT_GRAY = SURFACE_HIGHEST
ORANGE = TERTIARY
RED = ERROR
GREEN = SECONDARY
BROWN = SURFACE_HIGH
PURPLE = PRIMARY
TRAIL_COLOR = TERTIARY
PREVIEW_COLOR = PRIMARY
PANEL_COLOR = SURFACE_CONTAINER
SUN_YELLOW = TERTIARY
CLOUD_WHITE = PRIMARY
EXPLOSION_YELLOW = TERTIARY
EXPLOSION_RED = ERROR
TEXT_FONT = "inter,arial"
DATA_FONT = "jetbrains mono,menlo,consolas,monospace"

# Config of the starting position of cannon and bullet
CANNON_X = 95
CANNON_Y = GROUND_Y - 28



#Set up / Config of a list to store each level
# Think of this like a struct in C
# Each level has a target and soan arrray of obstacles
LEVELS = [
    {
        "name": "Level 1", #name of level
        "target": (700, GROUND_Y - 38, 25), # position of the target
        "obstacles": [], # list of obstacles using with their position
        "lesson": "When using a shallow arc more power is needed." # Lessson to be learned from the level
    },
    {
        "name": "Level 2",
        "target": (760, GROUND_Y - 38, 25),
        "obstacles": [
            pygame.Rect(500, GROUND_Y - 150, 35, 150)
        ],
        "lesson": "A higher angler increases the vertical component and clears obstacles."
    },
    {
        "name": "Level 3",
        "target": (790, GROUND_Y - 170, 25),
        "obstacles": [
            pygame.Rect(430, GROUND_Y - 130, 35, 130),
            pygame.Rect(610, GROUND_Y - 230, 35, 160),
            pygame.Rect(700, GROUND_Y - 90, 90, 25)
        ],
        "lesson": "The height of the target changes the time needed to reach it."
    },
    {
        "name": "Final Level",
        "target": (805, GROUND_Y - 90, 24),
        "obstacles": [
            pygame.Rect(480, GROUND_Y - 170, 32, 170),
            pygame.Rect(650, GROUND_Y - 95, 32, 95),
            pygame.Rect(650, GROUND_Y - 285, 32, 90)
        ],
        "lesson": "Minor adjustments to angle and power have major impacts on the bullet."
    }
]

######################
### END OF CONFIGS ###
######################







#############################################
### START OF HELPER FUNCTIONS DECLARATION ###
#############################################


# inital function that accepts angle in degrees and power then splits into x and y components
# important note: pygame y-axis is downward facing, so to get upward velocity we have store it as a negative y value. (minus + minus = plus)
def get_initial_velocity(angle_degrees, power):
    
    # converting the accepted angle into radian, this vital as sin and cos functions from math library expects radians, Passign it degrees with break the application
    angle_radians = math.radians(angle_degrees)
   
   
    # calculate the horizontal component for the velocity using cos function
    vx = power * math.cos(angle_radians)
    
    # getting the vertical component, (need a negative value for the power as the default behaviour of pygame y axix is to point down)
    vy = -power * math.sin(angle_radians)
    
    
    # returning the vertical and horizantal components
    return vx, vy


# fucntion to predict the bullet path using basic bullet motion formulas
# note: we use the ideal bullet equations to predict the best shot however, at the end of the run we can compare to frame by frame game result
def calculate_bullet_theory(angle_degrees, power, landing_y):

    # Use the first helper function to get the vertical and horizontal components
    vx, vy = get_initial_velocity(angle_degrees, power)
   
    # as the vertical component is stored with a negative value, we convert it to positive for easy use
    # positives are usually easier to work with and troubleshoot
    upward_vy = -vy
    
    
    # calculate how far the bullet has to fall from the shooting height to landing height
    drop_to_landing = landing_y - CANNON_Y

    # calculate the square root to use when we will calculate the flight time.
    discriminant = upward_vy * upward_vy + 2 * GRAVITY * drop_to_landing

    
    if discriminant < 0 or vx <= 0:
        time_of_flight = 0 # just set the flight time to 0 when discriminant is 0 (basically we can't find a realistic theorectical value so we just set it as 0)
    else:
        time_of_flight = (upward_vy + math.sqrt(discriminant)) / GRAVITY # figuring out how long the bullet will stay in the air

    # find the peak of the curve, I.e when the bullet reaches the highest point
    apex_time = upward_vy / GRAVITY    
    
    # calculate the max height possible by the bullet at least theorectically
    max_height = (upward_vy * upward_vy) / (2 * GRAVITY)
    
    #calculat the max horizontal distane possibel for the bullet
    predicted_range = vx * time_of_flight

    # estimated landing position of the bullet
    landing_x = CANNON_X + predicted_range

    return {
        # show the radian of the angle that was entered in degrees
        "angle_radians": math.radians(angle_degrees),
        
        # horizontal component
        "vx": vx,
        
        # vertical component
        "vy": vy,
        
        # estimated/ theoretical flight time
        "time_of_flight": time_of_flight,
        
        # estimated/ theoretical apex or highest point
        "apex_time": apex_time,
        
        # estimated/ theoretical max height of the bullet
        "max_height": max_height,
        
        # estimated/ theoretical max range of the bullet
        "range": predicted_range,
        
        # estimated/ theoretical landing position of bullet
        "landing_x": landing_x
    }

# function to check if a estimated bullet path will hit the an obstacle
# this is used to reject any path that will hit an obstacle
def path_hits_obstacle(angle_degrees, power, obstacles, target_x):

    # resuse the trigs to get starting vertical and horizontal components
    vx, vy = get_initial_velocity(angle_degrees, power)

    
    if vx <= 0:
        return True # end funcion if horizontal component is less than or equal to 0

    max_time = (target_x - CANNON_X) / vx # 
    if max_time <= 0:
        return True # end execution if max time is equal or lesser than 0

    # set value for how many points to sample in the prediction path
    steps = 40
    
    for step in range(1, steps + 1):
        
        time_value = max_time * step / steps # time value at one sample point
        path_x = CANNON_X + vx * time_value # horizontal position at time of sample point.
        path_y = CANNON_Y + vy * time_value + 0.5 * GRAVITY * time_value * time_value # predicted y or vertical position at the sample point
        sample_rect = pygame.Rect(int(path_x - 4), int(path_y - 4), 8, 8) # create a temp collision box around the sample pt

        if path_y > GROUND_Y:
            return True # break loop and end function if the vertical component is lower than the ground

        for obstacle in obstacles:
            if sample_rect.colliderect(obstacle):
                return True # break loop and end function the temp rectangle collides with an actual obstacle

    return False # signal that nothing collides and we are good


# function to sort the suggested path by the error rate
# essentially ranking the best suggested path
# loop back here, need to double check this works good!!!!
def get_suggestion_error(suggestion):
    return suggestion["error"]

# function to create the explosion for when the bullet hits the taget, all we are doing is creating a simple burst like animation
def create_explosion(x, y):
    particles = [] # list to hold all particlees
    
    # list of direction that particles should move in and follow
    directions = [
   
        #co-ordinate pairs for the direction
        (0, -1),
        (1, -1),
        (-1, 0),
        (1, 0),
        (-1, 1),
        (0, 1),
        (1, 1),
        (-2, -1),
        (2, -1),
        (-2, 1),
        (2, 1)
        
    ]

    for direction in directions:
        
        # store the x val of the co-ordinate
        direction_x = direction[0]
       
        # store the y val
        direction_y = direction[1]
        
        #setting up the movement for one individual particle
        particle = {
            "x": x,
            "y": y,
            "vx": direction_x * 95, #movement is x axis
            "vy": direction_y * 95, # movement in y axis
            "life": 0.55, #set visible time or lifespan
            "color": EXPLOSION_YELLOW # set colour
        }

        if direction_x < 0:
            particle["color"] = EXPLOSION_RED # setting some special particles as red

        particles.append(particle) #update the particle list 

    return particles



# function used to moves and then kills the old explosion particles during each frame of the game
def update_explosion(particles, dt):

    still_alive = [] # list to hold particles that should still be visible

    for particle in particles:
        particle["life"] = particle["life"] - dt #decrease particle lifespan by the time passed by the individual frame
        particle["vy"] = particle["vy"] + GRAVITY * 0.35 * dt # add a litlle bit of gravity to the explosion partical y component
        particle["x"] = particle["x"] + particle["vx"] * dt # move the particle on the x axis a little bit using velocity and time
        particle["y"] = particle["y"] + particle["vy"] * dt # move on y axis based on time and velocity
        
        # keep the explosion particle if it has a little bit of life still left
        if particle["life"] > 0:
            still_alive.append(particle)

    return still_alive # return particles with life still elft


# function to write each explosion particle as a little circle
def draw_explosion(screen, particles):
    
    for particle in particles:
       
        radius = int(4 + particle["life"] * 10) # set particle size based on how much life is left. More life == bigger particle
        
        #using defualt pygame function to create the circle
        pygame.draw.circle(
            screen,
            particle["color"], 
            (int(particle["x"]), int(particle["y"])), #location of particle
            radius
        )

# fucntion to quickly find the best power and angle combinations
def find_best_shots(level):
   
    target_x = level["target"][0] # x position from the level 
    target_y = level["target"][1] # y position form the level
    suggestions = [] # list that will store angle and power combinations

    for angle in range(MIN_ANGLE, MAX_ANGLE + 1, HELPER_ANGLE_STEP):
        
        
        for power in range(MIN_POWER, MAX_POWER + 1, HELPER_POWER_STEP):

            vx, vy = get_initial_velocity(angle, power) # getting x and y components to be used later

            if vx <= 0:
                continue # if x component is less than 0 skip the next loop execution

            time_to_target_x = (target_x - CANNON_X) / vx 

            if time_to_target_x <= 0:
                continue # if the time is less than or equal to 0 just skip to next iteration

            # estimated y postion when the bulet reaches the target x position
            predicted_y = CANNON_Y + vy * time_to_target_x + 0.5 * GRAVITY * time_to_target_x * time_to_target_x
            vertical_error = abs(predicted_y - target_y) # get a value for how far the prediction is from the target height

            if path_hits_obstacle(angle, power, level["obstacles"], target_x):
                vertical_error = vertical_error + 200 # add some abitrary penulties if the bullet hits an obstacle

            # add a possible bullet shot to the list of suggestions
            suggestions.append({
                "angle": angle,
                "power": power,
                "error": vertical_error, # the arbitray error value that we can then use to rank the suggestions
                "time": time_to_target_x,
                "predicted_y": predicted_y
            })

    # sort the suggested shots by the error value
    suggestions.sort(key=get_suggestion_error)
    return suggestions[:3] # only surface or return the top three to the user

# define the bullet class
# the methods of this class deal with bullet movement, position, shooting, updating, drawing and ressting the bullet
class Bullet:

    # set defualts for the bullet when this class is instantiated
    def __init__(self):
        self.radius = 11
        self.reset() # ensures bullet is in its starting state

    # method to always make sure the bullet starts in the cannon
    def reset(self):
    
        self.x = CANNON_X # set the x position as the value of the cannon
        self.y = CANNON_Y # set the y position
        self.vx = 0 # set horizontal velocity as 0
        self.vy = 0 # set y velocity as 0
        
        
        self.start_y = CANNON_Y  # set the sarting height so that the max height calculations will work
        self.time_since_fire = 0 # reset the timer for the shot
        self.max_height = 0 # reset max height recorded for the bullet to 0
        self.trail = [] # clear the bullet trail
        self.is_moving = False # set moving flag as false
        self.has_fired = False
        self.impact_result = "" # clear previosu collision result
        self.actual_range = 0 # reset the mesaured range of the bullet

    # set up method that shoots the bullet
    # special note: angle has to be converted from degress to radians for math functions and trgrs are used to find velocity parts
    def fire(self, angle_degrees, power):
       
        self.vx, self.vy = get_initial_velocity(angle_degrees, power) # set x an y velocity components based on angle and power

        #update important flags
        self.is_moving = True
        self.has_fired = True
        self.time_since_fire = 0
        self.max_height = 0
        self.trail = []
        self.impact_result = ""
        self.actual_range = 0

    # function to update the bullet movement in every frmae
    # note: gravity increases the y velocity over time
    def update(self, dt):
        if self.is_moving:
            self.time_since_fire = self.time_since_fire + dt # increase the flight timer by the change in time

            self.vy = self.vy + GRAVITY * dt # apply gravity over time
            self.x = self.x + self.vx * dt # update x position using velocity and tiem
            self.y = self.y + self.vy * dt # update y position

            
            self.trail.append((int(self.x), int(self.y))) # save the previous position to update the bullet trail
           
           
            if len(self.trail) > 180:
                self.trail.pop(0) # have to limit the trail by removing the older value from the stack

            
            current_height = self.start_y - self.y
            
            # set max height
            if current_height > self.max_height:
                self.max_height = current_height

    # method to stop the bullet
    def stop(self):
        self.is_moving = False

    # method to record the result of shot and stop the bullet
    # need to store the result to compare with the estimations
    def finish(self, result):
        self.impact_result = result
        self.actual_range = self.x - CANNON_X # store the horizontal distance
        self.stop()
        # Line explanation: This calls the stop method to stop movement.

    
    # method for the bullet trail
    def draw(self, screen):

        # draw the trail of the bullet
        for point in self.trail:
            pygame.draw.circle(screen, TERTIARY_CONTAINER, point, 6)
            pygame.draw.circle(screen, TRAIL_COLOR, point, 3) 

        pygame.draw.circle(screen, TERTIARY_CONTAINER, (int(self.x), int(self.y)), self.radius + 5) # draw a slightly bigger circle for a glow like effect
        pygame.draw.circle(screen, ORANGE, (int(self.x), int(self.y)), self.radius) # main bullet is drawn here
        pygame.draw.circle(screen, SECONDARY, (int(self.x), int(self.y)), self.radius, 2) # thin line around the bullet so that it is easier to see

    # set up collision for the bullet
    # essentially collision uses rectangles around the bullet
    def get_rect(self):

        return pygame.Rect(
            int(self.x - self.radius),
            int(self.y - self.radius),
            self.radius * 2,
            self.radius * 2
        )


# function to set up my text on the screen
def draw_text(screen, text, size, x, y, color):
    font = pygame.font.SysFont(TEXT_FONT, size)
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y)) # this is where the prepared text is passed to the screen

# special function to handle drawing numbers
# without this function sometimes number render weirdly and the game looks bad
def draw_data_text(screen, text, size, x, y, color):
    font = pygame.font.SysFont(DATA_FONT, size)
    text_surface = font.render(text, True, color)
    screen.blit(text_surface, (x, y))

# function to handle wrapping of text in the view port
# this is vital as otherwise text escapes the view port
def draw_wrapped_text(screen, text, size, x, y, max_width, color):
    font = pygame.font.SysFont(TEXT_FONT, size)
    words = text.split()
    lines = []
    current_line = "" # start with empty line and then loop from there

    for word in words:
        test_line = word if current_line == "" else current_line + " " + word # Temporarily add the next word so we can check if the line still fits
        
        # If the test line fits then we can keep it otherwise new line
        if font.size(test_line)[0] <= max_width:
            current_line = test_line 
        else:
            lines.append(current_line)
            current_line = word
    
    #update the val of current line
    if current_line != "":
        lines.append(current_line)

    index = 0 # used to tack which line we are on 
    for line in lines:
        text_surface = font.render(line, True, color)
        screen.blit(text_surface, (x, y + index * (size + 4)))
        index = index + 1 # move to the next line

# special function for centering text on the passed in x axis value
def draw_centered_text(screen, text, size, center_x, y, color):
    font = pygame.font.SysFont(TEXT_FONT, size, bold=True)
    text_surface = font.render(text, True, color)
    text_rect = text_surface.get_rect() # get the rectangle area around the text
    text_rect.centerx = center_x # set the center to the value passed in
    text_rect.y = y # set the top y of the rectangle to the y value passed in
    screen.blit(text_surface, text_rect)

# set up the information panel
def draw_panel(screen, x, y, width, height, title):
    pygame.draw.rect(screen, SURFACE_HIGH, (x - 2, y - 2, width + 4, height + 4))
    pygame.draw.rect(screen, PANEL_COLOR, (x, y, width, height))
    pygame.draw.rect(screen, OUTLINE_VARIANT, (x, y, width, height), 1)
    pygame.draw.line(screen, SECONDARY, (x, y), (x + width, y), 2)
    draw_text(screen, title, 18, x + 14, y + 12, PRIMARY) # using the draw text function defined way earlier
    pygame.draw.line(screen, OUTLINE_VARIANT, (x + 12, y + 42), (x + width - 12, y + 42), 1)

# function to draw the cannon on the screen and the power bar
def draw_cannon(screen, angle_degrees, power):
    #setting up cannon lenght and barrel end
    cannon_length = 65
    angle_radians = math.radians(angle_degrees)
    end_x = CANNON_X + cannon_length * math.cos(angle_radians)
    end_y = CANNON_Y - cannon_length * math.sin(angle_radians)
    
    # draw the circle pivot, barrel and barell tip
    pygame.draw.circle(screen, PRIMARY_CONTAINER, (CANNON_X, CANNON_Y), 30)
    pygame.draw.circle(screen, SECONDARY, (CANNON_X, CANNON_Y), 30, 2)
    pygame.draw.line(screen, SECONDARY, (CANNON_X, CANNON_Y), (end_x, end_y), 8)
    pygame.draw.line(screen, PRIMARY, (CANNON_X, CANNON_Y), (end_x, end_y), 3)
    pygame.draw.circle(screen, SECONDARY, (int(end_x), int(end_y)), 8)

   # set up the three points for the cannon base
    base_points = [
        (CANNON_X - 45, GROUND_Y),
        (CANNON_X + 45, GROUND_Y),
        (CANNON_X, GROUND_Y - 50)
    ]
    
    # actually drawing the triangle base
    pygame.draw.polygon(screen, SURFACE_HIGH, base_points)
    pygame.draw.polygon(screen, SECONDARY, base_points, 2)

    # set up the power bar (both its position and relative size)
    bar_x = 35
    bar_y = GROUND_Y + 20
    bar_width = 130
    bar_height = 16
    
    # set the current power value as the amount to fill up the power bar to
    power_fraction = (power - MIN_POWER) / (MAX_POWER - MIN_POWER)
    fill_width = int(bar_width * power_fraction)
    
    # draw empty power bar
    pygame.draw.rect(screen, SURFACE_LOWEST, (bar_x, bar_y, bar_width, bar_height))
    
    # draw the filled power bar based on th power value
    pygame.draw.rect(screen, SECONDARY, (bar_x, bar_y, fill_width, bar_height))
    
    
    # set a thin line on the power bar so users can see it
    pygame.draw.rect(screen, OUTLINE, (bar_x, bar_y, bar_width, bar_height), 1)
    
    # use the earlier function to actually set a label for the power bar
    draw_text(screen, "Power", 16, bar_x, bar_y - 24, ON_SURFACE)


# function to set up and draw the dotted preview of how far the bullet will travel
# note: we have to use the same starting point as the real bullet
def draw_trajectory_preview(screen, angle_degrees, power, obstacles, target):

    
    preview_vx, preview_vy = get_initial_velocity(angle_degrees, power)

    # start the preview at the cannon
    preview_x = CANNON_X
    preview_y = CANNON_Y
    
    # set a small value to pass as if the bullet was actually moving
    preview_dt = 0.08
    
    
    # establsh the target's postion
    target_x = target[0]
    target_y = target[1]
    target_radius = target[2]

    # limit the preview trail up to a max of 95 individual steps
    step = 0
    while step < 95:
        
        # have to apply the graivty to the verical component
        preview_vy = preview_vy + GRAVITY * preview_dt
        
        # moving the preview point using the current velocity
        preview_x = preview_x + preview_vx * preview_dt
        preview_y = preview_y + preview_vy * preview_dt

        # using a pitter patter pattern, ie we draw every other point to created the dotted preview
        if step % 2 == 0:
            
            pygame.draw.circle(screen, PREVIEW_COLOR, (int(preview_x), int(preview_y)), 4) # draw the outer cirlce
            pygame.draw.circle(screen, SECONDARY, (int(preview_x), int(preview_y)), 2) # draw the inner preview circle
        
        
       #break if we escape the viewport of hit the ground
        if preview_x < 0 or preview_x > PLAY_AREA_RIGHT or preview_y > GROUND_Y:
            break

       # check collision using a temp rectangle
        preview_rect = pygame.Rect(int(preview_x - 4), int(preview_y - 4), 8, 8)
        
        # check the tempt rectangle against all obstacles for collision
        for obstacle in obstacles:
            if preview_rect.colliderect(obstacle):
                step = 95 # force the preview loop to end as we would be hitting an obstacle at this point


        # check the distance betwen preview pt and target in the x axis
        distance_x = preview_x - target_x
       
       #check for y axis
        distance_y = preview_y - target_y
       
        # find straight line distance 
        distance = math.sqrt(distance_x * distance_x + distance_y * distance_y)
       
       # kill the preview if the path hits the target
        if distance <= target_radius:
            break
        
        step = step + 1

# function to set up a level with the obstacles and target
def draw_level(screen, level, target_visible):
    # set up the target using the center and radius values from the level struct / list
    target_x = level["target"][0]
    target_y = level["target"][1]
    target_radius = level["target"][2]
    
    
    # draw all of the obstacles
    # all obstacles are rectangles so they are easy to draw directly
    for obstacle in level["obstacles"]:
        pygame.draw.rect(screen, SURFACE_HIGH, obstacle)
        pygame.draw.rect(screen, OUTLINE, obstacle, 1)
        pygame.draw.line(screen, SECONDARY, obstacle.topleft, obstacle.topright, 2)

    # Draw the taget if the visible flag is true
    if target_visible:
        pygame.draw.circle(screen, PRIMARY_CONTAINER, (target_x, target_y), target_radius + 7)
        pygame.draw.circle(screen, SECONDARY, (target_x, target_y), target_radius + 7, 2)
        pygame.draw.circle(screen, ERROR, (target_x, target_y), target_radius)
        pygame.draw.circle(screen, SURFACE_LOWEST, (target_x, target_y), target_radius - 8)
        pygame.draw.circle(screen, TERTIARY, (target_x, target_y), target_radius - 16)
        pygame.draw.circle(screen, SECONDARY, (target_x, target_y), target_radius, 2)


# fucntion to draw the little background details to make the game look a little bit more realistic
def draw_background_details(screen):
    
    pygame.draw.rect(screen, SURFACE_LOWEST, (0, 0, PLAY_AREA_RIGHT, HEIGHT))

    
    # adding some grid lines across the background verticall
    # bump up by +80 each time so it looks good
    grid_x = 0
    while grid_x < PLAY_AREA_RIGHT:
        pygame.draw.line(screen, SURFACE_LOW, (grid_x, 0), (grid_x, GROUND_Y), 1)
        grid_x = grid_x + 80

    # set the horizontal grid lines (same principles as the vertical lines)
    grid_y = 40
    while grid_y < GROUND_Y:
        pygame.draw.line(screen, SURFACE_LOW, (0, grid_y), (PLAY_AREA_RIGHT, grid_y), 1)
        grid_y = grid_y + 80

    # add some little circles so the bg is not plain
    # Jaquiza suggested we add this
    pygame.draw.circle(screen, PRIMARY_CONTAINER, (90, 90), 38)
    pygame.draw.circle(screen, PRIMARY, (90, 90), 38, 2)
    pygame.draw.circle(screen, SECONDARY, (210, 120), 3)
    pygame.draw.circle(screen, TERTIARY, (370, 82), 3)
    pygame.draw.circle(screen, PRIMARY, (570, 132), 3)

# function to set the ground for the level.
def draw_ground(screen):
   
    pygame.draw.rect(screen, GROUND_GREEN, (0, GROUND_Y, PLAY_AREA_RIGHT, GROUND_HEIGHT))
    pygame.draw.rect(screen, GROUND_DARK, (0, GROUND_Y, PLAY_AREA_RIGHT, 8)) #add a small strip so the ground is easier to see
    pygame.draw.line(screen, PRIMARY, (0, GROUND_Y + 18), (PLAY_AREA_RIGHT, GROUND_Y + 18), 1) # slight highlights Makes it easier to see

# function to set up side pannel for the math and analysis details
# split the gameplay from the core math explanations
def draw_analysis_background(screen):
    pygame.draw.rect(screen, SURFACE, (PLAY_AREA_RIGHT, 0, WIDTH - PLAY_AREA_RIGHT, HEIGHT))
    pygame.draw.line(screen, SECONDARY, (PLAY_AREA_RIGHT, 0), (PLAY_AREA_RIGHT, HEIGHT), 2) # vertical divider line


# function to set up the math panel that is on the right
def draw_math_panel(screen, angle_degrees, power, bullet):
    # set up the sizing and postioning for this panel
    panel_x = 885
    panel_y = 15
    panel_width = 370
    panel_height = 320

    # draw the outline panel that the words will be in
    draw_panel(screen, panel_x, panel_y, panel_width, panel_height, "Math Panel")

    # Calculate the bullets theorecitcals values based on the power and angle current values
    # will compare the actual against these predicted values
    theory = calculate_bullet_theory(angle_degrees, power, GROUND_Y - bullet.radius)
   

    # before the fire show an estimated starting velocity
    # after fire display the real velocity as it changes during movement
    if bullet.has_fired:
        shown_vx = bullet.vx
        shown_vy = bullet.vy
    else:
        shown_vx = theory["vx"]
        shown_vy = theory["vy"]
    
    # show the current angle, velocity components, time, gravity, range and power values
    draw_data_text(screen, "Angle degrees: " + str(round(angle_degrees, 1)), 15, panel_x + 14, panel_y + 55, ON_SURFACE)
    draw_data_text(screen, "Angle radians: " + str(round(theory["angle_radians"], 2)), 15, panel_x + 14, panel_y + 78, ON_SURFACE)
    draw_data_text(screen, "Power: " + str(int(power)), 15, panel_x + 14, panel_y + 101, ON_SURFACE)
    draw_data_text(screen, "vx = power cos(angle): " + str(round(shown_vx, 1)), 15, panel_x + 14, panel_y + 124, SECONDARY)
    draw_data_text(screen, "vy = -power sin(angle): " + str(round(shown_vy, 1)), 15, panel_x + 14, panel_y + 147, SECONDARY)
    draw_data_text(screen, "Time: " + str(round(bullet.time_since_fire, 2)) + " s", 15, panel_x + 14, panel_y + 170, ON_SURFACE)
    draw_data_text(screen, "Gravity: " + str(GRAVITY) + " px/s^2", 15, panel_x + 14, panel_y + 193, TERTIARY)
    draw_data_text(screen, "Theory flight time: " + str(round(theory["time_of_flight"], 2)) + " s", 15, panel_x + 14, panel_y + 216, ON_SURFACE)
    draw_data_text(screen, "Theory max height: " + str(round(theory["max_height"], 1)) + " px", 15, panel_x + 14, panel_y + 239, ON_SURFACE)
    draw_data_text(screen, "Sim max height: " + str(round(bullet.max_height, 1)) + " px", 15, panel_x + 14, panel_y + 262, ON_SURFACE)
    draw_data_text(screen, "Theory range: " + str(round(theory["range"], 1)) + " px", 15, panel_x + 14, panel_y + 285, ON_SURFACE)
    draw_data_text(screen, "Actual range: " + str(round(bullet.actual_range, 1)) + " px", 15, panel_x + 14, panel_y + 306, ON_SURFACE)

# function to set up the equation panel
def draw_equation_panel(screen):
    
    # set up the size and positioning of the panels
    panel_x = 885
    panel_y = 345
    panel_width = 370
    panel_height = 135

    # draw the main outline so that the text can go in
    draw_panel(screen, panel_x, panel_y, panel_width, panel_height, "Bullet Equations")

    # show the horizontal and vertical component equations to the user that the game is using behind the scenes
    draw_data_text(screen, "x = x0 + vx * t", 15, panel_x + 14, panel_y + 55, SECONDARY)
    draw_data_text(screen, "y = y0 + vy * t + 0.5 * g * t^2", 15, panel_x + 14, panel_y + 77, SECONDARY)
    
    # just add a simple explanation
    # delon suggested this
    draw_text(screen, "velocity changes position", 14, panel_x + 14, panel_y + 106, ON_SURFACE_VARIANT)
    draw_text(screen, "gravity changes vertical velocity", 14, panel_x + 14, panel_y + 124, ON_SURFACE_VARIANT)

# function to set up the helper panel for game players
def draw_helper_panel(screen, level, suggestions, show_helper):
    # setup the positoning and size
    panel_x = 885
    panel_y = 490
    panel_width = 370
    panel_height = 145

    # had to add this so that the panel height is increased to fit all of the suggestions
    # tweak by Tarico
    if show_helper:
        panel_height = 170 + len(suggestions) * 19

    
    draw_panel(screen, panel_x, panel_y, panel_width, panel_height, "Aiming Analysis")
    draw_wrapped_text(screen, level["lesson"], 14, panel_x + 14, panel_y + 54, panel_width - 28, ON_SURFACE)

    # if hidden show the instuctions instead of shot hints
    if not show_helper:
        draw_text(screen, "Press H to reveal calculated shots.", 14, panel_x + 14, panel_y + 96, ON_SURFACE_VARIANT)
        draw_text(screen, "This uses trig + bullet equations.", 14, panel_x + 14, panel_y + 118, ON_SURFACE_VARIANT)
        return

    # show only the best suggestions
    draw_text(screen, "Best formula-based shots:", 14, panel_x + 14, panel_y + 96, TERTIARY)

    # make sure each suggestion is on it's own line
    index = 0 # I'm using this index for both line number and spacing vertically
    for suggestion in suggestions:
        text_y = panel_y + 121 + index * 19
        
        
        # Build the displayed text using the suggested angle, power, and error value.
        # The error shows how close the calculated shot is expected to be to the target.

        # set the display text using the suggested angle, power and error val
        # Note: error means how close the shot is estimated to be next to the target
        shot_text = (
            str(index + 1) + ". angle " + str(suggestion["angle"]) +

            " deg, power " + str(suggestion["power"]) +

            ", error " + str(round(suggestion["error"], 1))

        )
        draw_data_text(screen, shot_text, 14, panel_x + 14, text_y, ON_SURFACE)
        index = index + 1

# function to set up the pannel to show the controls to the user
def draw_controls(screen):
    #set the position
    x = 25
    y = 15

    # actually draw the controls on screen
    draw_text(screen, "Controls", 20, x, y, PRIMARY)
    draw_text(screen, "UP/DOWN: angle   LEFT/RIGHT: power   SPACE: fire", 15, x, y + 30, ON_SURFACE)
    draw_text(screen, "R: reset attempt   N: next level after hit   H: helper", 15, x, y + 53, ON_SURFACE_VARIANT)

# fucntion to show level info and attempt information for the level
def draw_game_info(screen, level_number, level, attempts, message, message_color):
    # positioning
    info_x = 600
    info_y = 15
    
    # level and level name, and number of attempts
    draw_data_text(screen, "Level: " + str(level_number + 1) + " / " + str(len(LEVELS)), 18, info_x, info_y, SECONDARY)
    draw_text(screen, level["name"], 18, info_x, info_y + 28, ON_SURFACE)
    draw_data_text(screen, "Attempts: " + str(attempts), 18, info_x, info_y + 56, TERTIARY)

    # if extra info such as misses etc, then show it
    if message != "":
        draw_centered_text(screen, message, 25, PLAY_AREA_RIGHT // 2, 92, message_color)

# function to show group members names on start screen
def draw_member_names(screen, x, y):
    draw_text(screen, "Group Members", 18, x, y, PRIMARY)
    
    # putting each member in a new line
    index = 0 
    for member in GROUP_MEMBERS:
        draw_text(screen, member, 16, x, y + 32 + index * 28, ON_SURFACE)
        index = index + 1

# Function to create the start screen for the game
def draw_start_screen(screen):

    # clear screen then draw bg before we add the start menu wording
    screen.fill(SURFACE_LOWEST)
    draw_background_details(screen)

    # size and positioning
    panel_x = 160
    panel_y = 90
    panel_width = 960
    panel_height = 520
    
    # info for start screen
    draw_panel(screen, panel_x, panel_y, panel_width, panel_height, "CSE1202 Group Project")
    draw_centered_text(screen, "Arc Attack Chronicles: CSE1202 Edition", 48, WIDTH // 2, panel_y + 72, SECONDARY)
    draw_wrapped_text(screen, PROJECT_SUMMARY, 18, panel_x + 60, panel_y + 190, panel_width - 120, ON_SURFACE)
    draw_text(screen, "Math Topics", 18, panel_x + 60, panel_y + 285, PRIMARY)
    draw_text(screen, "Trigonometry: angle, radians, sine, cosine, velocity components", 16, panel_x + 60, panel_y + 320, ON_SURFACE)
    draw_text(screen, "Calculus: velocity, acceleration, gravity, and motion over time", 16, panel_x + 60, panel_y + 350, ON_SURFACE)
    draw_member_names(screen, panel_x + 600, panel_y + 285)
    draw_centered_text(screen, "Press ENTER to begin", 22, WIDTH // 2, panel_y + 455, TERTIARY)

# function to display end screen
def draw_end_screen(screen):
    # make sure to clear screen and redraw bg
    screen.fill(SURFACE_LOWEST)
    draw_background_details(screen)

    # size
    panel_x = 190
    panel_y = 125
    panel_width = 900
    panel_height = 455
    
    #actual info
    draw_panel(screen, panel_x, panel_y, panel_width, panel_height, "Game Complete")
    draw_centered_text(screen, "Thank You, We hoped you had a blast", 48, WIDTH // 2, panel_y + 82, SECONDARY)
    draw_centered_text(screen, "All levels were cleared.", 24, WIDTH // 2, panel_y + 145, PRIMARY)
    draw_wrapped_text(
        screen,
        "This game used trigonometry to set the fire velocity and calculus to update the bullets position over time.",
        18,
        panel_x + 70,
        panel_y + 210,
        panel_width - 140,
        ON_SURFACE
    )
    
    draw_centered_text(screen, "Press ENTER to restart or ESC to quit", 22, WIDTH // 2, panel_y + 355, TERTIARY)

# Fucntion to check colisions between target, ground, obstacles etc
# this had to be refactored to be used all over
def check_collisions(bullet, level):
    
    # get bullet temp rect so it can be used for comparisons
    bullet_rect = bullet.get_rect()

    # get target center pos and radius from lvl
    target_x = level["target"][0]
    target_y = level["target"][1]
    target_radius = level["target"][2]

    #check if bullet has hit target
    # compare bullet center and target center
    distance_x = bullet.x - target_x
    distance_y = bullet.y - target_y
    distance = math.sqrt(distance_x * distance_x + distance_y * distance_y)
    
    # if the distance is less than the two radii together then we hit
    if distance <= bullet.radius + target_radius:
        bullet.finish("target")
        return "target"

    # if temp rect overlaps obsatacles then we hit an obstacle
    for obstacle in level["obstacles"]:
        if bullet_rect.colliderect(obstacle):

            bullet.finish("obstacle")

            return "obstacle"


    # check if we hit the gound
    # we need to use bullet.radius checks the bottom of the bullet, not just the center
    if bullet.y + bullet.radius >= GROUND_Y:
        bullet.finish("miss")
        return "miss"

    # make sure we didn't go off screen
    # add a little extra so bullet can go slightly off screen before ending user attempt
    if bullet.x < -40 or bullet.x > PLAY_AREA_RIGHT + 40 or bullet.y < -200 or bullet.y > HEIGHT + 40:
        bullet.finish("miss")
        return "miss"

    # no collision then the bullet is still active
    return "none"

# function to rest lvl
def reset_level(bullet):
    bullet.reset()
    return "" # clear all previous feed back

# fucntion to keep numbers within a range
# super useful for setting boundaries
def clamp(value, smallest, largest):
    if value < smallest:
        return smallest
    
    if value > largest:
        return largest

    return value

##########################################
### END OF HELPER FUNCTION DECLARATION ###
##########################################




##########################################
### START OF MAIN FUNCTION DECLARATION ###
##########################################

# setting up the main execution loop for the game
def main():
   # init pygame, set up game window and other important properties
    pygame.init()
    screen = pygame.display.set_mode((WIDTH, HEIGHT))
    pygame.display.set_caption("Arc Attack Chronicles: CSE1202 Edition")
    clock = pygame.time.Clock()

    # instantiate bullet class/ object
    bullet = Bullet()
   
    # setup the game initial state
    # note: game start at lvl 1 with default values
    current_level = 0
    angle_degrees = 45
    power = 350
    attempts = 0
    message = ""
    message_color = BLACK
    target_was_hit = False
    show_helper = False
    helper_cache = {}
    explosion_particles = []
    game_screen = "start"

    running = True
    
    # actual game loop starts here
    while running:
        
        # limit game to a set FPS value
        dt = clock.tick(FPS) / 1000

        # handling for in game event such as key presses etc
        for event in pygame.event.get():
            #end game if quit or window close
            if event.type == pygame.QUIT:
                running = False

            # handle input
            if event.type == pygame.KEYDOWN:
                
                # esc quits game
                if event.key == pygame.K_ESCAPE:
                    running = False


                #enter starts game
                if game_screen == "start":
                    if event.key == pygame.K_RETURN:
                        game_screen = "play"
    

                # Enter restarts game from lvl 1
                elif game_screen == "end":
                    if event.key == pygame.K_RETURN:

                        #reset everyting on restart
                        current_level = 0
                        angle_degrees = 45
                        power = 350
                        attempts = 0
                        message = ""
                        target_was_hit = False
                        explosion_particles = []
                        bullet.reset()
                        game_screen = "play"

               # only have input passed wehn user is on game window
               # this is important other wise multi-windows and multi monitor setup breaks the game
               # noted by Delon and Tarico
                elif game_screen == "play":
                    
                    # only allow angle and power adjustment if the bullet is not fired
                    if not bullet.has_fired and not target_was_hit:
                        if event.key == pygame.K_UP:
                            angle_degrees = angle_degrees + ANGLE_CHANGE
                        if event.key == pygame.K_DOWN:
                            angle_degrees = angle_degrees - ANGLE_CHANGE
                        if event.key == pygame.K_RIGHT:
                            power = power + POWER_CHANGE
                        if event.key == pygame.K_LEFT:
                            power = power - POWER_CHANGE

                        # keep values inside the boundary limits
                        angle_degrees = clamp(angle_degrees, MIN_ANGLE, MAX_ANGLE)
                        power = clamp(power, MIN_POWER, MAX_POWER)

                        
                        # shoot the bullet using the angle and power set by user and count it as new attempt
                        if event.key == pygame.K_SPACE:
                            bullet.fire(angle_degrees, power)
                            attempts = attempts + 1
                            message = ""

                    # Reset lvl if miss or collision
                    if event.key == pygame.K_r:
                        message = reset_level(bullet)
                        target_was_hit = False
                        explosion_particles = []

                    # turn on or off helper panels
                    if event.key == pygame.K_h:
                        show_helper = not show_helper

                    # lvl up: Move to next lvl if targer hit
                    if event.key == pygame.K_n and target_was_hit:
                        current_level = current_level + 1

                        # if no lvls show end screen, otherwise rest for the next lvl
                        if current_level >= len(LEVELS):
                            game_screen = "end"
                        else:
                            bullet.reset()
                            attempts = 0
                            target_was_hit = False
                            explosion_particles = []
                            message = ""
                            angle_degrees = 45
                            power = 350

        # Added functionality so that player can hold down buttons to set angle and power
        # added by Tarico (note different from keydown as we don't want individual press we need hold functionality)
        if game_screen == "play" and not bullet.has_fired and not target_was_hit:
            pressed_keys = pygame.key.get_pressed()

            # change angle and power continously using time change( we just multiply by that)
            if pressed_keys[pygame.K_UP]:
                angle_degrees = angle_degrees + HOLD_ANGLE_SPEED * dt
            if pressed_keys[pygame.K_DOWN]:
                angle_degrees = angle_degrees - HOLD_ANGLE_SPEED * dt
            if pressed_keys[pygame.K_RIGHT]:
                power = power + HOLD_POWER_SPEED * dt
            if pressed_keys[pygame.K_LEFT]:
                power = power - HOLD_POWER_SPEED * dt
            
            #ensure it stays within limits
            angle_degrees = clamp(angle_degrees, MIN_ANGLE, MAX_ANGLE)
            power = clamp(power, MIN_POWER, MAX_POWER)
            power = int(power)

        # showing the right screen based on game state
        if game_screen == "start":
            draw_start_screen(screen)

        elif game_screen == "end":
            draw_end_screen(screen)

        elif game_screen == "play":
            
            # get lvl data
            current_level_data = LEVELS[current_level]
            
            # calculate sugesstions and store them once so that we are somewhat efficient
            if current_level not in helper_cache:
                helper_cache[current_level] = find_best_shots(current_level_data)
            suggestions = helper_cache[current_level]
           
           
            # update bullet and explosion particles based on frame
            bullet.update(dt)
            explosion_particles = update_explosion(explosion_particles, dt)

            # only check for collison if the bullet is moving
            if bullet.is_moving:
                collision_result = check_collisions(bullet, current_level_data)

                # if we hit target show happy path message and start explosion animation
                if collision_result == "target":
                    if current_level == len(LEVELS) - 1:
                        message = "Final target hit! Press N to finish."
                    else:
                        message = "Target hit! Press N for next level."
                        
                    message_color = GREEN
                    target_was_hit = True
                    
                    # creat the explosion at target location
                    target_x = current_level_data["target"][0]
                    target_y = current_level_data["target"][1]
                    explosion_particles = create_explosion(target_x, target_y)

                # if we hit an obstacle show bad path message
                if collision_result == "obstacle":
                    message = "Obstacle hit! Press R to retry."
                    message_color = RED

                # if we miss show bad path message
                if collision_result == "miss":
                    message = "Missed! Press R to retry."
                    message_color = RED

            # draw the full game screen from bg to front
            screen.fill(SKY_BLUE)
            draw_background_details(screen)
            draw_ground(screen)
            draw_analysis_background(screen)

            # show predicted path only before shot and before the target is hit
            if not bullet.has_fired and not target_was_hit:
                draw_trajectory_preview(screen, angle_degrees, power, current_level_data["obstacles"], current_level_data["target"])

            # draw game objects
            draw_cannon(screen, angle_degrees, power)
            draw_level(screen, current_level_data, not target_was_hit)
            draw_explosion(screen, explosion_particles)
            bullet.draw(screen)
            
            # draw the info panels at the rihgt
            draw_math_panel(screen, angle_degrees, power, bullet)
            draw_equation_panel(screen)
            draw_helper_panel(screen, current_level_data, suggestions, show_helper)
            draw_controls(screen)
            draw_game_info(screen, current_level, current_level_data, attempts, message, message_color)

        # update the display window so everything is visible
        pygame.display.flip()

    # close and exit game
    pygame.quit()
    sys.exit()
    
########################################
### END OF MAIN FUNCTION DECLARATION ###
########################################




##################################
### START OF PROGRAM EXECUTION ###
##################################
if __name__ == "__main__":
    main()
################################
### END OF PROGRAM EXECUTION ###
################################
