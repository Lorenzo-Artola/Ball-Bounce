"""
Name: Lorenzo Artola
Date: 5/15/2026

Description: Due to foreseen and controllable circumstances, I have had to make an entirely
different game than the one I planned to make for this project, with little to no time left 
I have made this ball bounce game that I thought of and remembered from an App i played before, 
as well as inspired by the chicken drop project. My original game was a take on Piano tiles but 
I cant seem to get it to work so I have made this instead which was also fun. 

I hope you enjoy it for what it is.

PS. A lot of youtubin, googling and copilot explanations/ augements were used to make this game, but i did write most of the code
except for the brick grid and ball movement / direction collisions because i just wasnt understanding how to make it move the way i wanted """

# Needed Imports to use pygame (Pain in the butt at first to reinstall it on mac)
import pygame
import sys

pygame.init() # Initializing the pygame library so we can 

# The display the user sees when they run the game, starts blank (black) but we fill it in later
WIDTH, HEIGHT = 600, 800
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Breakout Game")

# Clock to control the frame rate and font for displaying text
clock = pygame.time.Clock()
FONT = pygame.font.SysFont("Arial", 28)

# Defining the colors we are going to use (had to look them up online)
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
RED   = (255, 80, 80)
BLUE  = (80, 80, 255)
GREEN = (80, 255, 80)

# Paddle 
paddle_width, paddle_height = 120, 15 # Establishing size of the rectangle paddle
paddle = pygame.Rect(WIDTH//2 - paddle_width//2, HEIGHT - 40, paddle_width, paddle_height) #positioning the paddle in the bottom center of the screen and defining its a rectangle object
paddle_speed = 8 # How fast we can move the paddle left and right

# Ball
ball_radius = 10 # How big the ball is
ball_x, ball_y = WIDTH//2, HEIGHT//2 #positioning the ball in the middle of the screen (had AI help lowkey)
ball_dx, ball_dy = 5, -5

# Bricks   (Had to look up how to make a grid of bricks and how to use lists to store them, I am still learning this stuff)
brick_rows = 2 
brick_cols = 4
brick_width = WIDTH // brick_cols
brick_height = 30

bricks = [] # list to store the bricks
for row in range(brick_rows):
    for col in range(brick_cols):
        brick = pygame.Rect(col * brick_width, row * brick_height + 50, brick_width - 2, brick_height - 2) # this is creating the rectangle objects and positioning them on the top of the screen
        bricks.append(brick)

# Score
score = 0

game_over = False #its false right now but we have a function for when its true later
won = False
def reset_game(): #A function yayyyy (resets the game and puts it back in the starting position)
    global ball_x, ball_y, ball_dx, ball_dy, score, bricks, game_over #calling the vars outside of this function becasue the wouldnt change
    ball_x, ball_y = WIDTH // 2, HEIGHT // 2 # resets ball to middle
    ball_dx, ball_dy = 5, -5 # ball speed a direction
    score = 0 #resets the score
    won = False
    game_over = False # no longer game over
    bricks = [pygame.Rect(col * brick_width, row * brick_height + 50, brick_width - 2, brick_height - 2) #rebuilding the bricks 
              for row in range(brick_rows)
              for col in range(brick_cols)]


# Game loop (Where the magic happens)
while True: #while the game is running, keep going until one of the conditions to end the game happened
    for event in pygame.event.get(): #This is constantly checking for mouse and keyboard events by the user
        if event.type == pygame.QUIT: #like if the user clicks the little x  button to close the window/game
            pygame.quit()
            sys.exit()
        if event.type == pygame.KEYDOWN:  #this is cheecking what key was pressed down and then has a sub condidition to see if R or ESC was pressed to quit the game or reset it
            if event.key == pygame.K_r and game_over: #R
                reset_game()
            if event.key == pygame.K_ESCAPE and game_over: #ESC
                pygame.quit()
                sys.exit()

    # Paddle movement
    keys = pygame.key.get_pressed()
    if not game_over:
        if keys[pygame.K_LEFT] and paddle.left > 0: #Left arrow key and checks to make sure the paddle doesnt go off the screen
            paddle.x -= paddle_speed # moves the paddle from the left (subtracting means left)
        if keys[pygame.K_RIGHT] and paddle.right < WIDTH: #Right arrow key and checks to make sure the paddle doesnt go off the screen
            paddle.x += paddle_speed # Moves the paddle from the right (adding means right)

        # ball movement
        ball_x += ball_dx # Takes the ball coordinates (X) and adds the speed/direction (dx) to move the ball left and right
        ball_y += ball_dy # Takes the ball coordinates (Y) and adds the speed/direction (dy) to move the ball up and down

        # Wall collisions
        if ball_x - ball_radius <= 0 or ball_x + ball_radius >= WIDTH:
            ball_dx *= -1 #if the ball touches the left or right edge of the screen, it flips the directions of the ball, like it bounced :)
        if ball_y - ball_radius <= 0:
            ball_dy *= -1 # same logic but for the top part of the screen, flips it to do down

        # Paddle collision
        if paddle.collidepoint(ball_x, ball_y + ball_radius):
            ball_dy *= -1 #makes the ball "bounce" off the paddle by flipping the direction positive (up)

        # Brick collisions
        hit_index = None
        for i, brick in enumerate(bricks): #going throught the list of bricks in the grid and checking them
            if brick.collidepoint(ball_x, ball_y): #chekc if the ball touches the brick
                hit_index = i #checks which brick in the grid was hit
                ball_dy *= -1 #bounces the ball off the brick and flipping it down
                score += 10 # adds 10 points for the brick hit
                break

        if hit_index is not None: #if a brick was hit on the list, remove it with pop (it deletes that brick from the list and we see it removed on the screen)
            bricks.pop(hit_index)

            if len(bricks) == 0: # Win condition, if no bricks we win and triggers won to be true text and game over options
                game_over = True
                won = True

        # Lose condition
        if ball_y > HEIGHT: #checks if the ball goes below the screen, (unsavable) then triggers the game over condition to become true 
            game_over = True

    # Drawing (oo so fun) (its filling the screen with black, creating a blue paddle, white ball, red bricks, and the text green)
    screen.fill(BLACK)

    # Draw paddle
    pygame.draw.rect(screen, BLUE, paddle)

    # Draw ball
    pygame.draw.circle(screen, WHITE, (ball_x, ball_y), ball_radius)

    # Draw bricks
    for brick in bricks: # makes sure EACH brick is red, not just one
        pygame.draw.rect(screen, RED, brick)

    # Draw score
    score_text = FONT.render(f"Score: {score}", True, GREEN) # displays the score in real time by checking the score variable updating from bricks hit
    screen.blit(score_text, (10, 10))

    if game_over: #whenever the game over becomes true, this happenssss so that you dont see it all the time
        if won: #won text
            game_over_text = FONT.render("You Win! Press R to restart or Esc to quit.", True, GREEN)
        else:
            game_over_text = FONT.render("Game Over! Press R to restart or Esc to quit.", True, RED) #game over text, you lost womp womp
        text_rect = game_over_text.get_rect(center=(WIDTH // 2, HEIGHT // 2)) #both of the texts are centered 
        screen.blit(game_over_text, text_rect) # actually puts the text on the screen

    pygame.display.flip() #constantly updates the display to the changes in the code, like the ball moving, bricks disappearing, score updating, stuff like that.
    clock.tick(60) #runs the game at 60 fps, makes it UBER smooth, if it was lower you could see the ball and paddle be chopped asf in motion