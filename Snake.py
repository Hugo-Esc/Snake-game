import random
import tkinter
# tk-interface (graphical use interface library)

ROWS = 25
COLS = 25
TILE_SIZE = 25

WINDOW_WIDTH = TILE_SIZE * ROWS
WINDOW_HEIGHT = TILE_SIZE * COLS

class Tile:
    def __init__(self, x, y):
        self.x = x
        self.y = y

#game window
window = tkinter.Tk()
window.title("Snake Game")
window.resizable(False, False)
canvas = tkinter.Canvas(window, bg = "black", width=WINDOW_WIDTH, height=WINDOW_HEIGHT, 
                        borderwidth = 0, highlightthickness = 0)

canvas.pack()
window.update()

#center the window on the screen
window_width = window.winfo_width()
window_height = window.winfo_height()
screen_width = window.winfo_screenwidth()
screen_height = window.winfo_screenheight()

window_x = (screen_width // 2) - (window_width // 2)
window_y = (screen_height // 2) - (window_height // 2)

#format "(w)x(h)+(x)+(y)"
window.geometry(f"{window_width}x{window_height}+{window_x}+{window_y}")

#initizalize game
snake = Tile(5*TILE_SIZE, 5*TILE_SIZE) #single tile, snake's head
food = Tile(10*TILE_SIZE, 10*TILE_SIZE) #single tile, food

snake_body = [] #multiple snake tiles
velocityX = 0
velocityY = 0
game_over = False
score = 0

def change_direction(e): #e - event
    #print(e)
    #print(e.keysym)
    global velocityX, velocityY, game_over

    if (game_over):
        return
    
    if (e.keysym == "Up" and velocityY != 1): #prevent snake from going in the opposite direction
        velocityX = 0
        velocityY = -1
    elif (e.keysym == "Down" and velocityY != -1):
        velocityX = 0
        velocityY = 1
    elif (e.keysym == "Left" and velocityX != 1):
        velocityX = -1
        velocityY = 0
    elif (e.keysym == "Right" and velocityX != -1):
        velocityX = 1
        velocityY = 0

def move():
    global snake, food, snake_body, game_over, score
    if (game_over):
        return

    if (snake.x < 0 or snake.x >= WINDOW_WIDTH or snake.y < 0 or snake.y >= WINDOW_HEIGHT):
        game_over = True
        return

    for tile in snake_body:
        if (snake.x == tile.x and snake.y == tile.y):
            game_over = True
            return
        
    #collision with food
    if (snake.x == food.x and snake.y == food.y):
        #generate new food
        snake_body.append(Tile(food.x, food.y)) 
        #add current head position to snake body before moving

        food.x = random.randint(0, COLS - 1) * TILE_SIZE
        food.y = random.randint(0, ROWS - 1) * TILE_SIZE
        score += 1

        #add new tile to snake body
        snake_body.append(Tile(snake.x, snake.y))

    #update snake snake body
    for i in range(len(snake_body) - 1, -1, -1):
        title = snake_body[i]
        if (i == 0):
            title.x = snake.x
            title.y = snake.y
        else:
            prev_title = snake_body[i - 1]
            title.x = prev_title.x
            title.y = prev_title.y

    snake.x += velocityX * TILE_SIZE
    snake.y += velocityY * TILE_SIZE

def draw():
    global snake, food, snake_body, game_over, score
    move()
    canvas.delete("all") #clear the canvas before redrawing

    #draw food
    canvas.create_rectangle(food.x, food.y, food.x + TILE_SIZE,
                             food.y + TILE_SIZE, fill="red")

    #draw snake
    canvas.create_rectangle(snake.x, snake.y, snake.x + TILE_SIZE,
                             snake.y + TILE_SIZE, fill="green")

    for tile in snake_body:
        canvas.create_rectangle(tile.x, tile.y, tile.x + TILE_SIZE,
                                 tile.y + TILE_SIZE, fill="green")

    if (game_over):
        canvas.create_text(WINDOW_WIDTH // 2, WINDOW_HEIGHT // 2, text=f"Game Over: {score} Apples", 
                           fill="white", font=("Arial", 24))
    else:
        canvas.create_text(50, 20, text=f"Apples: {score}", fill="white", font=("Arial", 16))

    window.after(100, draw) #100m = 1/10 second, 10 frames per second

draw() 

#main loop
window.bind("<KeyRelease>", change_direction)
window.mainloop()



