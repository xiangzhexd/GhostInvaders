r"""""
Welcome to GHOST INVADERS!!!!
Our team aims every players will gain memorable experience
There are some simple things you need to know before the game!
When there is no enemies on the screen, please press down the space button on the keyboard.
Feel boring looking at the "massacre"? U can press "w" on the key board to speed up!
If you cannot run the code, please make sure you have opened the local folders at the explore sidebar!
"""""
import pygame
import sys
import json
import os
import game  #import "our module" for the main function

# Initialize Pygame
pygame.init()

# Set up display
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Game Menu Example")

# Load music and sounds
pygame.mixer.init()
loop_music_path = 'projectmusicandimages/maintheme.mp3'
sound_file = 'projectmusicandimages/buttonsound.mp3'
pygame.mixer.music.load(loop_music_path)
button_sound = pygame.mixer.Sound(sound_file)

# Load background image
bg_image_path = 'projectmusicandimages/mainbackground.png'
background_image = pygame.image.load(bg_image_path).convert()
background_image = pygame.transform.scale(background_image, (WIDTH, HEIGHT))

# Load button images
start_image_path = 'projectmusicandimages/startbutton.png'
exit_image_path = 'projectmusicandimages/exitbutton.png'
start_button_image = pygame.image.load(start_image_path).convert_alpha()
exit_button_image = pygame.image.load(exit_image_path).convert_alpha()

# Scale factor for button images
scale = .8  # Adjust this value as needed (1 for original size, 1.5 for 150%, etc.)
button_width = int(start_button_image.get_width() * scale)
button_height = int(start_button_image.get_height() * scale)

# Scale button images
start_button_image = pygame.transform.scale(start_button_image, (button_width, button_height))
exit_button_image = pygame.transform.scale(exit_button_image, (button_width, button_height))

def show_error_screen(message):
    font = pygame.font.Font(None, 36)
    text_surface = font.render(message, True, (255, 0, 0))  # Red text
    text_rect = text_surface.get_rect(center=(WIDTH // 2, HEIGHT // 2))

    while True:
        screen.fill((0, 0, 0))  # Clear the screen
        screen.blit(text_surface, text_rect)  # Display the error message

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                return  # Exit the error screen and return to the login screen

        pygame.display.flip()


# Function to apply color tint
def apply_tint(image, tint_color):
    tinted_image = image.copy()
    tinted_image.fill(tint_color, special_flags=pygame.BLEND_RGB_MULT)
    return tinted_image

# Load user data from JSON file
def load_users():
    if not os.path.exists("users.json"):
        with open("users.json", "w") as f:
            json.dump({}, f) #generate a json file if there is no "user.json"
    with open("users.json", "r") as f:
        return json.load(f)

# Save user data to JSON file
def save_users(users):
    with open("users.json", "w") as f:
        json.dump(users, f)

# Function for registering a new user
def register_user(username, password):
    users = load_users()
    if username in users:
        return False  # Username already exists
    users[username] = password
    save_users(users)
    return True  # Registration successful

# Function for logging in a user
def login_user(username, password):
    users = load_users()
    return users.get(username) == password  # Check if username and password match

# Function to display the login/register interface
def show_login_screen():
    # Load background image and music
    bg_image_path = 'projectmusicandimages/loginbackground.png'
    loop_music_path = 'projectmusicandimages/maintheme.mp3'
    sound_file = 'projectmusicandimages/buttonsound.mp3'

    background_image = pygame.image.load(bg_image_path).convert()
    background_image = pygame.transform.scale(background_image, (WIDTH, HEIGHT))  # Scale it to fit the screen

    pygame.mixer.music.load(loop_music_path)
    pygame.mixer.music.play(-1)  # Loop the music
    button_sound = pygame.mixer.Sound(sound_file)

    font = pygame.font.Font(None, 36)
    # x,y,width,height
    input_box_username = pygame.Rect(50, 480, 200, 40)
    input_box_password = pygame.Rect(50, 535, 200, 40)
    color_inactive = pygame.Color('lightskyblue3')
    color_active = pygame.Color('dodgerblue2')
    color = color_inactive
    color_password = color_inactive
    active_username = False
    active_password = False
    username = ''
    password = ''
    mode = 'login'  # 'login' or 'register'

    # Define placeholder texts
    placeholder_username = "user"
    placeholder_password = "password"

    # Load button images
    login_image_path = 'projectmusicandimages/login.png'
    register_image_path = 'projectmusicandimages/register.png'
    
    # Load the images
    login_button_image = pygame.image.load(login_image_path)
    register_button_image = pygame.image.load(register_image_path)

    # Set the desired size for the buttons
    button_width = 200
    button_height = 50

    # Scale the button images to the desired size
    login_button_image = pygame.transform.scale(login_button_image, (button_width, button_height))
    register_button_image = pygame.transform.scale(register_button_image, (button_width, button_height))

    # Define button rectangles for positioning
    login_button_rect = login_button_image.get_rect(center=(400, 500))  # Centered position for Login button
    register_button_rect = register_button_image.get_rect(center=(400, 500))  # Centered position for Register button

    button_color = (0, 255, 0)  # Color for buttons
    button_hover_color = (0, 200, 0)  # Hover color for buttons

    while True:
        screen.blit(background_image, (0, 0))  # Draw the background

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if input_box_username.collidepoint(event.pos):
                    active_username = True
                    active_password = False
                elif input_box_password.collidepoint(event.pos):
                    active_password = True
                    active_username = False
                else:
                    active_username = False
                    active_password = False
                color = color_active if active_username else color_inactive
                color_password = color_active if active_password else color_inactive

                # Check if the toggle area is clicked
                # Check if the toggle area is clicked
                mouse_x, mouse_y = event.pos

                # Get the width of the toggle surface
                toggle_width = toggle_surface.get_width()

                # Calculate the left and right edges of the toggle area
                toggle_left = toggle_x - (toggle_width // 2)  # Left edge
                toggle_right = toggle_x + (toggle_width // 2)  # Right edge
                toggle_top = toggle_y - 20  # You can adjust this value for the top edge
                toggle_bottom = toggle_y + 20  # You can adjust this value for the bottom edge

                if mode == 'login' and toggle_left < mouse_x < toggle_right and toggle_top < mouse_y < toggle_bottom:
                    mode = 'register'
                    username = ''  # Clear username and password on switch
                    password = ''
                elif mode == 'register' and toggle_left < mouse_x < toggle_right and toggle_top < mouse_y < toggle_bottom:
                    mode = 'login'
                    username = ''  # Clear username and password on switch
                    password = ''


            if event.type == pygame.KEYDOWN:
                if active_username:
                    if event.key == pygame.K_BACKSPACE:
                        username = username[:-1]
                    else:
                        username += event.unicode
                if active_password:
                    if event.key == pygame.K_BACKSPACE:
                        password = password[:-1]
                    else:
                        password += event.unicode

            # Check if the login or register button is clicked
            if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:  # Left mouse button
                mouse_pos = event.pos  # Get mouse position
                if mode == 'login' and login_button_rect.collidepoint(mouse_pos):
                    button_sound.play()  # Play button sound
                    if not username or not password:  # Check for empty fields
                        show_error_screen("Please enter both username and password.")
                        continue
                    if login_user(username, password):
                        return  # Successful login
                    else:
                        show_error_screen("Login failed! Please try again.")
                elif mode == 'register' and register_button_rect.collidepoint(mouse_pos):
                    button_sound.play()  # Play button sound
                    if register_user(username, password):
                        print("Registration successful!")
                    else:
                        show_error_screen("Username already exists!")
                    username = ''
                    password = ''

        # Render the current username and password
        txt_surface_username = font.render(username, True, color)
        txt_surface_password = font.render('*' * len(password), True, color_password)
        screen.blit(txt_surface_username, (input_box_username.x + 5, input_box_username.y + 5))
        screen.blit(txt_surface_password, (input_box_password.x + 5, input_box_password.y + 5))

        # Draw the input boxes
        pygame.draw.rect(screen, color, input_box_username, 2)
        pygame.draw.rect(screen, color_password, input_box_password, 2)

        # Draw placeholders if fields are empty
        if not username:
            placeholder_surface_username = font.render(placeholder_username, True, (200, 200, 200))  # Light grey color
            screen.blit(placeholder_surface_username, (input_box_username.x + 5, input_box_username.y + 5))

        if not password:
            placeholder_surface_password = font.render(placeholder_password, True, (200, 200, 200))  # Light grey color
            screen.blit(placeholder_surface_password, (input_box_password.x + 5, input_box_password.y + 5))

        # Toggle between login and register mode
        toggle_text = "Register here" if mode == 'login' else "Log in here"
        toggle_surface = font.render(toggle_text, True, (255, 255, 255))
        toggle_x = WIDTH // 2
        toggle_y = 550 # Adjust the vertical position here
        toggle_rect = toggle_surface.get_rect(center=(toggle_x, toggle_y))
        screen.blit(toggle_surface, toggle_rect)

        

        # Draw the buttons using images
        # Draw the buttons using images
        if mode == 'login':
            screen.blit(login_button_image, login_button_rect)  # Draw Login button
            # Removed button text rendering for the login button
        else:
            screen.blit(register_button_image, register_button_rect)  # Draw Register button
          


        pygame.display.flip()

# Function to display the menu
def show_menu():
    pygame.mixer.music.play(-1)  # Loop the music
    while True:
        screen.blit(background_image, (0, 0))  # Draw background
        
        # Manual positioning for the buttons
        start_button_pos = (225, 505)  
        exit_button_pos = (425, 505)  

        # Get mouse position
        mouse_x, mouse_y = pygame.mouse.get_pos()

        # Button rectangles
        start_button_rect = start_button_image.get_rect(topleft=start_button_pos)
        exit_button_rect = exit_button_image.get_rect(topleft=exit_button_pos)

        # Define colors for hover 
        HOVER_COLOR = (192, 192, 192)  # Light grey
        
        # Initialize the button images to their default states
        current_start_button_image = start_button_image
        current_exit_button_image = exit_button_image

        # Check for hover and apply color effect
        if start_button_rect.collidepoint(mouse_x, mouse_y):
            current_start_button_image = apply_tint(start_button_image, HOVER_COLOR)  # Apply hover tint
            
            # Check for click effect
            if pygame.mouse.get_pressed()[0]:  # Left mouse button is pressed
                current_start_button_image = pygame.transform.scale(start_button_image, 
                    (int(button_width * 0.9), int(button_height * 0.9)))  # Scale down
            
        if exit_button_rect.collidepoint(mouse_x, mouse_y):
            current_exit_button_image = apply_tint(exit_button_image, HOVER_COLOR)  # Apply hover tint
            
            # Check for click effect
            if pygame.mouse.get_pressed()[0]:  # Left mouse button is pressed
                current_exit_button_image = pygame.transform.scale(exit_button_image, 
                    (int(button_width * 0.9), int(button_height * 0.9)))  # Scale down

        # Draw the buttons
        screen.blit(current_start_button_image, start_button_pos)
        screen.blit(current_exit_button_image, exit_button_pos)

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # Left mouse button
                    # Check if the start button is clicked
                    if start_button_rect.collidepoint(mouse_x, mouse_y):
                        button_sound.play()  # Play button sound
                        return  # Exit the menu to start the game
                    # Check if the exit button is clicked
                    elif exit_button_rect.collidepoint(mouse_x, mouse_y):
                        button_sound.play()  # Play button sound
                        pygame.quit()  # Quit the game
                        sys.exit()

        pygame.display.flip()

# Function for the game
def run_game():
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        # Game logic and rendering here
        game.main()
        pygame.display.flip()

# Main program
show_login_screen()  # Show the login screen first
show_menu()  # Show the menu
run_game()   # Start the game
