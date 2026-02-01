import pygame, sys
from pytmx.util_pygame import load_pygame

pygame.init()
screen = pygame.display.set_mode((900, 540))
pygame.display.set_caption("Platformer")
clock = pygame.time.Clock()

level_1 = load_pygame("Platformer game/Levels/level_1.tmx")


def level_1_creation(level_1):
    global level_complete
    ground_1 = level_1.get_layer_by_name("ground")
    lava_1 = level_1.get_layer_by_name("lava")
    background_1 = level_1.get_layer_by_name("background")
    door_1 = level_1.get_layer_by_name("door")
    level_creation(ground_1, lava_1, background_1, door_1)
    coin_collision(player_rect, coin_rects_1)
    for coins in coin_rects_1:
        screen.blit(coin_surf, (coins[0], coins[1]))
    for door_rect in door_rects:
        if door_rect.colliderect(player_rect):
            level_complete = 0
            player_rect.x = 40
            player_rect.y = 400


level_2 = load_pygame("Platformer game/Levels/level_2.tmx")


def level_2_creation(level_2):
    global level_complete
    ground_2 = level_2.get_layer_by_name("ground")
    lava_2 = level_2.get_layer_by_name("lava")
    background_2 = level_2.get_layer_by_name("background")
    door_2 = level_2.get_layer_by_name("door")
    level_creation(ground_2, lava_2, background_2, door_2)
    coin_collision(player_rect, coin_rects_2)
    for coins in coin_rects_2:
        screen.blit(coin_surf, (coins[0], coins[1]))
    for door_rect in door_rects:
        if door_rect.colliderect(player_rect):
            level_complete = 0
            player_rect.x = 40
            player_rect.y = 400


level_3 = load_pygame("Platformer game/Levels/level_3.tmx")


def level_3_creation(level_3):
    global level_complete
    ground_3 = level_3.get_layer_by_name("ground")
    lava_3 = level_3.get_layer_by_name("lava")
    background_3 = level_3.get_layer_by_name("background")
    door_3 = level_3.get_layer_by_name("door")
    level_creation(ground_3, lava_3, background_3, door_3)
    coin_collision(player_rect, coin_rects_3)
    for coins in coin_rects_3:
        screen.blit(coin_surf, (coins[0], coins[1]))
    for door_rect in door_rects:
        if door_rect.colliderect(player_rect):
            level_complete = 0
            player_rect.x = 40
            player_rect.y = 400


level_4 = load_pygame("Platformer game/Levels/level_4.tmx")


def level_4_creation(level_4):
    global level_complete
    ground_4 = level_4.get_layer_by_name("ground")
    lava_4 = level_4.get_layer_by_name("lava")
    background_4 = level_4.get_layer_by_name("background")
    door_4 = level_4.get_layer_by_name("door")
    level_creation(ground_4, lava_4, background_4, door_4)
    coin_collision(player_rect, coin_rects_4)
    for coins in coin_rects_4:
        screen.blit(coin_surf, (coins[0], coins[1]))
    for door_rect in door_rects:
        if door_rect.colliderect(player_rect):
            level_complete = 0
            player_rect.x = 40
            player_rect.y = 400


level_5 = load_pygame("Platformer game/Levels/level_5.tmx")


def level_5_creation(level_5):
    global level_complete
    ground_5 = level_5.get_layer_by_name("ground")
    lava_5 = level_5.get_layer_by_name("lava")
    background_5 = level_5.get_layer_by_name("background")
    door_5 = level_5.get_layer_by_name("door")
    level_creation(ground_5, lava_5, background_5, door_5)
    coin_collision(player_rect, coin_rects_5)
    for coins in coin_rects_5:
        screen.blit(coin_surf, (coins[0], coins[1]))
    for door_rect in door_rects:
        if door_rect.colliderect(player_rect):
            level_complete = 0
            player_rect.x = 40
            player_rect.y = 400


level_6 = load_pygame("Platformer game/Levels/level_6.tmx")


def level_6_creation(level_6):
    global level_complete
    ground_6 = level_6.get_layer_by_name("ground")
    lava_6 = level_6.get_layer_by_name("lava")
    background_6 = level_6.get_layer_by_name("background")
    door_6 = level_6.get_layer_by_name("door")
    level_creation(ground_6, lava_6, background_6, door_6)
    coin_collision(player_rect, coin_rects_6)
    for coins in coin_rects_6:
        screen.blit(coin_surf, (coins[0], coins[1]))
    for door_rect in door_rects:
        if door_rect.colliderect(player_rect):
            level_complete = 0
            player_rect.x = 40
            player_rect.y = 400


level_7 = load_pygame("Platformer game/Levels/level_7.tmx")


def level_7_creation(level_7):
    global level_complete
    ground_7 = level_7.get_layer_by_name("ground")
    lava_7 = level_7.get_layer_by_name("lava")
    background_7 = level_7.get_layer_by_name("background")
    door_7 = level_7.get_layer_by_name("door")
    level_creation(ground_7, lava_7, background_7, door_7)
    coin_collision(player_rect, coin_rects_7)
    for coins in coin_rects_7:
        screen.blit(coin_surf, (coins[0], coins[1]))
    for door_rect in door_rects:
        if door_rect.colliderect(player_rect):
            level_complete = 0
            player_rect.x = 40
            player_rect.y = 400

level_8 = load_pygame("Platformer game/Levels/level_8.tmx")


def level_8_creation(level_8):
    global level_complete
    ground_8 = level_8.get_layer_by_name("ground")
    lava_8 = level_8.get_layer_by_name("lava")
    background_8 = level_8.get_layer_by_name("background")
    door_8 = level_8.get_layer_by_name("door")
    level_creation(ground_8, lava_8, background_8, door_8)
    coin_collision(player_rect, coin_rects_8)
    for coins in coin_rects_8:
        screen.blit(coin_surf, (coins[0], coins[1]))
    for door_rect in door_rects:
        if door_rect.colliderect(player_rect):
            level_complete = 0
            player_rect.x = 40
            player_rect.y = 400


def main_menu():
    click_play = False
    background = pygame.image.load(
        "Platformer game/graphics/main menu/background.png"
    ).convert_alpha()
    background_rect = background.get_rect(topleft=(0, 0))
    screen.blit(background, background_rect)
    play_button = pygame.image.load(
        "Platformer game/graphics/main menu/play_button.png"
    ).convert_alpha()
    play_button_inverted = pygame.image.load(
        "Platformer game/graphics/main menu/play_button_inverted.png"
    ).convert_alpha()
    play_button_rect = play_button.get_rect(center=(450, 270))
    screen.blit(play_button, play_button_rect)
    mouse_pos = pygame.mouse.get_pos()
    if play_button_rect.collidepoint((mouse_pos)):
        screen.blit(play_button_inverted, play_button_rect)
        pressed = pygame.mouse.get_pressed()
        if pressed[0] == True:
            click_play = True
    return click_play


def level_selecter():
    lives = 3
    global level_complete
    background = pygame.image.load(
        "Platformer game/graphics/main menu/background.png"
    ).convert_alpha()
    background_rect = background.get_rect(topleft=(0, 0))
    screen.blit(background, background_rect)
    level_1_button = pygame.image.load(
        "Platformer game/graphics/main menu/Level_1_button.png"
    ).convert_alpha()
    level_1_button_rect = level_1_button.get_rect(center=(90, 90))
    level_2_button = pygame.image.load(
        "Platformer game/graphics/main menu/Level_2_button.png"
    ).convert_alpha()
    level_2_button_rect = level_1_button.get_rect(center=(200, 90))
    level_3_button = pygame.image.load(
        "Platformer game/graphics/main menu/Level_3_button.png"
    ).convert_alpha()
    level_3_button_rect = level_1_button.get_rect(center=(320, 90))
    level_4_button = pygame.image.load(
        "Platformer game/graphics/main menu/Level_4_button.png"
    ).convert_alpha()
    level_4_button_rect = level_1_button.get_rect(center=(440, 90))
    level_5_button = pygame.image.load(
        "Platformer game/graphics/main menu/Level_5_button.png"
    ).convert_alpha()
    level_5_button_rect = level_1_button.get_rect(center=(560, 90))
    level_6_button = pygame.image.load(
        "Platformer game/graphics/main menu/Level_6_button.png"
    ).convert_alpha()
    level_6_button_rect = level_1_button.get_rect(center=(680, 90))
    level_7_button = pygame.image.load(
        "Platformer game/graphics/main menu/Level_7_button.png"
    ).convert_alpha()
    level_7_button_rect = level_1_button.get_rect(center=(800, 90))
    level_8_button = pygame.image.load(
        "Platformer game/graphics/main menu/Level_8_button.png"
    ).convert_alpha()
    level_8_button_rect = level_1_button.get_rect(center=(90, 200))
    screen.blit(level_1_button, level_1_button_rect)
    screen.blit(level_2_button, level_2_button_rect)
    screen.blit(level_3_button, level_3_button_rect)
    screen.blit(level_4_button, level_4_button_rect)
    screen.blit(level_5_button, level_5_button_rect)
    screen.blit(level_6_button, level_6_button_rect)
    screen.blit(level_7_button, level_7_button_rect)
    screen.blit(level_8_button, level_8_button_rect)
    mouse_pos = pygame.mouse.get_pos()
    pressed = pygame.mouse.get_pressed()
    if level_1_button_rect.collidepoint((mouse_pos)):
        level_1_button = pygame.transform.scale_by(level_1_button, 1.5)
        screen.blit(level_1_button, level_1_button_rect)
        if pressed[0] == True:
            level_complete = 1
    if level_2_button_rect.collidepoint((mouse_pos)):
        level_2_button = pygame.transform.scale_by(level_2_button, 1.5)
        screen.blit(level_2_button, level_2_button_rect)
        if pressed[0] == True:
            level_complete = 2
    if level_3_button_rect.collidepoint((mouse_pos)):
        level_3_button = pygame.transform.scale_by(level_3_button, 1.5)
        screen.blit(level_3_button, level_3_button_rect)
        if pressed[0] == True:
            level_complete = 3
    if level_4_button_rect.collidepoint((mouse_pos)):
        level_4_button = pygame.transform.scale_by(level_4_button, 1.5)
        screen.blit(level_4_button, level_4_button_rect)
        if pressed[0] == True:
            level_complete = 4
    if level_5_button_rect.collidepoint((mouse_pos)):
        level_5_button = pygame.transform.scale_by(level_5_button, 1.5)
        screen.blit(level_5_button, level_5_button_rect)
        if pressed[0] == True:
            level_complete = 5
    if level_6_button_rect.collidepoint((mouse_pos)):
        level_6_button = pygame.transform.scale_by(level_6_button, 1.5)
        screen.blit(level_6_button, level_6_button_rect)
        if pressed[0] == True:
            level_complete = 6
    if level_7_button_rect.collidepoint((mouse_pos)):
        level_7_button = pygame.transform.scale_by(level_7_button, 1.5)
        screen.blit(level_7_button, level_7_button_rect)
        if pressed[0] == True:
            level_complete = 7
    if level_8_button_rect.collidepoint((mouse_pos)):
        level_8_button = pygame.transform.scale_by(level_8_button, 1.5)
        screen.blit(level_8_button, level_8_button_rect)
        if pressed[0] == True:
            level_complete = 8
    return lives

tile_size = 30


def level_creation(ground, lava, background, door):
    for x, y, surf in background.tiles():
        screen.blit(surf, (x * tile_size, y * tile_size))
    for x, y, surf in ground.tiles():
        screen.blit(surf, (x * tile_size, y * tile_size))
        tile_rects.append(
            pygame.Rect(x * tile_size, y * tile_size, tile_size, tile_size)
        )
    for x, y, surf in lava.tiles():
        screen.blit(surf, (x * tile_size, y * tile_size))
        lava_rects.append(
            pygame.Rect(x * tile_size, y * tile_size, tile_size, tile_size)
        )
    for object in door:
        x = object.x
        y = object.y
        surf = object.image
        screen.blit(surf, (x, y))
        door_rects.append(pygame.Rect(x, y, 30, 60))


block_surf = pygame.image.load("Platformer game/graphics/block.png").convert_alpha()
ground_surf = pygame.image.load("Platformer game/graphics/grass.png").convert_alpha()
player_standing_surf = pygame.image.load(
    "Platformer game/graphics/character/character_idle.png"
).convert_alpha()
player_jump_left = pygame.image.load(
    "Platformer game/graphics/character/character_jump_left.png"
).convert_alpha()
player_jump_right = pygame.image.load(
    "Platformer game/graphics/character/character_jump_right.png"
).convert_alpha()
coin_surf = pygame.image.load("Platformer game/graphics/coin.png").convert_alpha()
font = pygame.font.Font("Platformer game/font/Classic Bold.ttf")
coins_collected = 0
player_standing = [player_standing_surf]
player_index = 0
player_surf = player_standing[player_index]
player_rect = player_surf.get_rect(midbottom=(45, 420))


screen_rect = screen.get_rect()

level_complete_1 = 0
state = {"main menu": False, "level_selection": True}
player_reset = False


def animation_player():
    global player_index
    if int(player_index) == 4:
        player_index = 0
    if moving_left == False and moving_right == False:
        player_index += 0.05
        if player_index < len(player_standing):
            player_surf = player_standing[0]
        if player_index >= len(player_standing):
            player_surf = player_standing[1]
    return player_surf


def coins_displayed(coins_collected):
    coins_collected_text = font.render(f"{coins_collected}", False, (255, 255, 255))
    text_new = pygame.transform.scale_by(coins_collected_text, 4)
    coin_new = pygame.transform.scale_by(coin_surf, 3)
    coin_rect_image = coin_new.get_rect(topleft=(0, 0))
    coins_collected_rect = text_new.get_rect(topleft=(52, 5))
    screen.blit(coin_new, coin_rect_image)
    screen.blit(text_new, coins_collected_rect)


gravity = 0
moving_right = False
moving_left = False
jump_counter = 1
coins_placed = 0


def player_gravity(gravity):
    gravity += 0.1
    if gravity > 3:
        gravity = 3
    player_rect.y += gravity


def collision_test_player(player_rect, tiles):
    hit_list_player = []
    for tile in tiles:
        if tile.colliderect(player_rect):
            hit_list_player.append(tile)
    return hit_list_player


def move_player(player_rect, movement, tiles):
    collision_types = {"top": False, "bottom": False, "left": False, "right": False}
    player_rect.x += movement[0]
    hit_list = collision_test_player(player_rect, tiles)
    for tile in hit_list:
        if movement[0] > 0:
            player_rect.right = tile.left
            collision_types["right"] = True
        if movement[0] < 0:
            player_rect.left = tile.right
            collision_types["left"] = True
    player_rect.y += movement[1]
    hit_list = collision_test_player(player_rect, tiles)
    for tile in hit_list:
        if movement[1] > 0:
            player_rect.bottom = tile.top
            collision_types["bottom"] = True
        if movement[1] < 0:
            player_rect.top = tile.bottom
            collision_types["top"] = True
            gravtiy = 3
    return player_rect, collision_types


def player_inputs(r, l):
    keys = pygame.key.get_pressed()
    if keys[pygame.K_a]:
        l = True
    if keys[pygame.K_d]:
        r = True
    return r, l


def lava_detection(player_rect, tiles, lives, moving_left, moving_right):
    for lava in tiles:
        if player_rect.colliderect(lava):
            moving_left = False
            moving_right = False
            player_rect.x = 40
            player_rect.y = 420
            lives -= 1
    return lives, moving_left, moving_right


def player_reset_function(player_rect):
    moving_left = False
    moving_right = False
    player_rect.x = 40
    player_rect.y = 400
    return moving_left, moving_right


# Coins
def count_number_coins(coins, coin_rects):
    no_coins = 0
    for obj in coins:
        x = obj.x
        y = obj.y
        coin_rects.append(pygame.Rect(x, y, 16, 16))
        no_coins += 1
    return no_coins


def coin_collision(player_rect, rects):
    global coins_collected
    for c in rects:
        if c.colliderect(player_rect):
            coins_collected += 1
            rects.remove(c)


coin_rects_1 = []
coins_1 = level_1.get_layer_by_name("coin")
no_coins_1 = count_number_coins(coins_1, coin_rects_1)
coin_rects_2 = []
coins_2 = level_2.get_layer_by_name("coin")
no_coins_2 = count_number_coins(coins_2, coin_rects_2)
coin_rects_3 = []
coins_3 = level_3.get_layer_by_name("coin")
no_coins_3 = count_number_coins(coins_3, coin_rects_3)
coin_rects_4 = []
coins_4 = level_4.get_layer_by_name("coin")
no_coins_4 = count_number_coins(coins_4, coin_rects_4)
coin_rects_5 = []
coins_5 = level_5.get_layer_by_name("coin")
no_coins_5 = count_number_coins(coins_5, coin_rects_5)
coin_rects_6 = []
coins_6 = level_6.get_layer_by_name("coin")
no_coins_6 = count_number_coins(coins_6, coin_rects_6)
coin_rects_7 = []
coins_7 = level_7.get_layer_by_name("coin")
no_coins_7 = count_number_coins(coins_7, coin_rects_7)
coin_rects_8 = []
coins_8 = level_8.get_layer_by_name("coin")
no_coins_8 = count_number_coins(coins_8, coin_rects_8)
lives = 3
game_active = True
click_play = False
level_complete = 0
counter = 0
gameover_screen = pygame.image.load(
    "Platformer game/graphics/Gameover screen.png"
).convert_alpha()

heart_full = pygame.image.load(
    "Platformer game/graphics/lives/full heart.png"
).convert_alpha()
heart_empty = pygame.image.load(
    "Platformer game/graphics/lives/empty heart.png"
).convert_alpha()


def lives_display(lives):
    if lives == 3:
        screen.blit(heart_full, (864, 0))
        screen.blit(heart_full, (826, 0))
        screen.blit(heart_full, (788, 0))
    if lives == 2:
        screen.blit(heart_empty, (864, 0))
        screen.blit(heart_full, (826, 0))
        screen.blit(heart_full, (788, 0))
    if lives == 1:
        screen.blit(heart_empty, (864, 0))
        screen.blit(heart_empty, (826, 0))
        screen.blit(heart_full, (788, 0))

player_left = pygame.image.load("Platformer game/graphics/character/character_left.png")
player_left_surf = player_left
last_pressed_right = True
last_pressed_left = False
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()
        if game_active:
            if level_complete > 0:
                if event.type == pygame.KEYDOWN:
                    if jump_counter == 1:
                        jump_counter = 0
                        if event.key == (pygame.K_SPACE) or event.key == pygame.K_UP:
                            if movement_player[0] > 0:
                                player_surf = player_jump_right
                            else:
                                player_left_surf = player_jump_left
                            gravity = -15
                            if collision["bottom"] == False:
                                gravity += 1.2
                                if gravity > 8:
                                    gravity = 8
                                player_rect.y += gravity

        elif game_active == False:
            counter += 1
            if counter > 10:
                if event.type == pygame.KEYDOWN:
                    level_complete = 0
                    game_active = True
                    lives = 3
                    counter = 0
    if game_active:
        if level_complete > 0:
            tile_rects = []
            door_rects = []
            lava_rects = []
            if level_complete == 1:
                level_1_creation(level_1)
            if level_complete == 2:
                level_2_creation(level_2)
            if level_complete == 3:
                level_3_creation(level_3)
            if level_complete == 4:
                level_4_creation(level_4)
            if level_complete == 5:
                level_5_creation(level_5)
            if level_complete == 6:
                level_6_creation(level_6)
            if level_complete == 7:
                level_7_creation(level_7)
            if level_complete == 8:
                level_8_creation(level_8)
            if last_pressed_right == True and last_pressed_left == False:
                screen.blit(player_surf, player_rect)
            elif last_pressed_right == False and last_pressed_left == True:
                screen.blit(player_left_surf, player_rect)
            moving_right, moving_left = player_inputs(moving_right, moving_left)
            lives, moving_left, moving_right = lava_detection(player_rect, lava_rects, lives, moving_left, moving_right)
            if player_reset:
                moving_left, moving_right = player_reset_function(player_rect)
                player_reset = False
            movement_player = [0, 0]
            if moving_right:
                last_pressed_right = True
                last_pressed_left = False
                movement_player[0] += 2.5
                moving_right = False
            if moving_left:
                last_pressed_right = False
                last_pressed_left = True
                movement_player[0] -= 2.5
                moving_left = False
            movement_player[1] += gravity
            player_rect, collision = move_player(player_rect, movement_player, tile_rects)

            if collision["bottom"] == False:
                jump_counter = 0
                gravity += 1.3
                if gravity > 8:
                    gravity = 8
            else:
                jump_counter = 1
                player_surf = player_standing_surf
                player_left_surf = player_left
            if collision["top"] == True:
                gravity = 6

            coins_displayed(coins_collected)
            lives_display(lives)
            if lives == 0:
                game_active = False
        if level_complete == 0:
            if click_play == False:
                click_play = main_menu()
            else:
                lives = level_selecter()
    elif game_active == False:
        screen.blit(gameover_screen, (0, 0))

    pygame.display.update()
    clock.tick(60)
