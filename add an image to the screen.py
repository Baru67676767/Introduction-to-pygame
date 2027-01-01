import pygame

#initialize pygame and screen dimensions
pygame.init()
SCREEN_WIDTH, SCREEN_HEIGHT = 500, 500

#initialize display surface and set title
display_surface = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
pygame.display.set_caption('adding image and background image')

#load and scale images directly
background_image = pygame.transform.scale(
    pygame.image.load('shinrabanshoman.jpg').convert(),
    (SCREEN_WIDTH, SCREEN_HEIGHT))

duck_image = pygame.transform.scale(
    pygame.image.load('duck.jpg').convert_alpha(),(200,200))
duck_rect = duck_image.get_rect(center=(SCREEN_WIDTH// 2, SCREEN_HEIGHT // 2-30))

#initialize font, render text, and set text position
text = pygame.font.Font(None,36).render('hello world', True, pygame.Color('black'))
text_rect = text.get_rect(center=(SCREEN_WIDTH // 2, SCREEN_HEIGHT //2 +110))

def game_loop():
    clock = pygame.time.Clock()
    running = True
    while running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running =False

        display_surface.blit(background_image, (0,0))
        display_surface.blit(duck_image, duck_rect)
        display_surface.blit(text, text_rect)

        pygame.display.flip()

        clock.tick(30)

    pygame.quit()

if __name__ == '__main__':
    game_loop()

