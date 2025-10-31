"""
Author: Lerato Mdluli. 
Description: Player uses keyboard arrow keys to chase the goal. A point is earned if the goal is caught.
"""

from graphics import Canvas
import time
import random
    
CANVAS_WIDTH = 400
CANVAS_HEIGHT = 400
SIZE = 20
NUM_COLS = CANVAS_HEIGHT // SIZE  # Figure out how many rows of cells we need
NUM_ROWS = CANVAS_WIDTH // SIZE # Figure out how many columns of cells we need
DELAY = 0.1     

def move_goal(canvas, goal):
    """
    move_goal moves goal to random coordinates.
    Params:
        canvas: canvas on which the square is drawn.
        goal: the square which is moved.      
    """
    random_x = random.randint(0, (NUM_COLS- 2)) * SIZE
    random_y = random.randint(0, (NUM_ROWS - 2)) * SIZE
    canvas.moveto(goal,random_x,random_y) 
    time.sleep(DELAY)

def display_points_scored(canvas, score):
    """
    display_points_scored displays the new score on the canvas.
    Params:  
        canvas: canvas on which the new score is displayed.
        score: the new score.
    """
    left_x = NUM_COLS * 3
    top_y = (NUM_ROWS - 1) * SIZE
    return canvas.create_text(left_x, top_y, f"{score}", font_size = 12, color = "red")  

def display_game_over_screen(canvas, score):
    """
    display_game_over_screen displays feedback for the user when the game ends.
    Params:  
        canvas: canvas on which the feedback is displayed.
        score: the final score.
    """
    canvas.create_text(NUM_COLS * 4, NUM_ROWS * 8, text = "Game Over!", font_size = 30, color = "white") 
    canvas.create_text(NUM_COLS * 3, NUM_ROWS * 10, text = "Your Score: ", font_size = 35, color = "white")
    canvas.create_text(NUM_COLS * 15, NUM_ROWS * 10, text = f" {score}", font_size = 35, color = "red")

def main():
    #make a canvas to draw objects on.
    canvas = Canvas(CANVAS_WIDTH, CANVAS_HEIGHT, "Baby Snake Game by Lerato Mdluli")    

    # create a 20 by 20 grid on the canvas    
    for r in range(NUM_COLS):
        for c in range(NUM_ROWS):
            grid_x = r * SIZE
            grid_y = c * SIZE
            grid_right_x = grid_x + SIZE
            grid_bottom_y = grid_y + SIZE
            canvas.create_rectangle(grid_x, grid_y, grid_right_x, grid_bottom_y, color="black", outline="black")

    #create a square representing the player.
    left_x = 0
    top_y = 0
    right_x = left_x + SIZE
    bottom_y = top_y + SIZE
    player = canvas.create_rectangle(left_x, top_y, right_x, bottom_y,"blue")

    #create a square representing the goal.
    start_x = (NUM_COLS - 2) * SIZE
    start_y = (NUM_ROWS - 2) * SIZE
    end_x = start_x + SIZE
    end_y = start_y + SIZE
    goal = canvas.create_rectangle(start_x, start_y, end_x, end_y,"red")  

    #create a label for points scored        
    label_x = SIZE // 2 
    label_y = (NUM_ROWS - 1) * SIZE
    label = canvas.create_text(label_x, label_y, text = "Points:", font_size = 12, color = "white") 
    
    #define variables that will be needed.  
    game_on = True   
    direction = "right"
    change_x = 0
    change_y = 0
    game_on = True
    score = 0      
    player_x = 0
    player_y = 0
    display_score = display_points_scored(canvas, score)
        
    while game_on: 
        if player_x < 0 or player_x > CANVAS_WIDTH or player_y < 0 or player_y > CANVAS_HEIGHT:
            game_on = False
            display_game_over_screen(canvas, score)
            canvas.moveto(goal, 420, 420)
            canvas.delete(label)
            canvas.delete(display_score)

        #handle keypress
        presses = canvas.get_new_key_presses()      
        if len(presses) > 0:
            key_pressed = presses[0].keysym  
        else:
            key_pressed = "none"
         
        if key_pressed == "Right":
            direction = "right"
            #print(f"key pressed is {key_pressed} \n")             
        elif key_pressed == "Left":
            direction = "left"
            #print(f"key pressed is {key_pressed} \n") 
        elif key_pressed == "Down":
            direction = "down"
            #print(f"key pressed is {key_pressed} \n") 
        elif key_pressed == "Up":
            direction = "up"
            #print(f"key pressed is {key_pressed} \n") 
        
        if direction == "left":        
            change_x = -SIZE 
            change_y = 0
                                                                        
        elif direction == "right":
            change_x = SIZE 
            change_y = 0  
                               
        elif direction == "up":
            change_x = 0
            change_y = -SIZE  
                                
        elif direction == "down": 
            change_x = 0
            change_y = SIZE  

        canvas.move(player, change_x, change_y)        
        player_x += change_x
        player_y += change_y
        canvas.update()          
        time.sleep(DELAY) 

        goal_x = canvas.get_left_x(goal)
        goal_y = canvas.get_top_y(goal)
               
        if player_x == goal_x and player_x + SIZE == goal_x + SIZE and player_y == goal_y and player_y + SIZE == goal_y + SIZE:  
            move_goal(canvas,  goal)
            score += 1
            canvas.delete(display_score)
            display_score = display_points_scored(canvas,score)

    canvas.mainloop()            

if __name__ == '__main__':
    main()