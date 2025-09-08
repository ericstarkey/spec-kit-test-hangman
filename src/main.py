import pygame
import sys
from wordlist import load_words, choose_word
from game_session import GameSession

pygame.init()

WIDTH, HEIGHT = 600, 400
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
FONT = pygame.font.SysFont('arial', 32)
SMALL_FONT = pygame.font.SysFont('arial', 24)
FPS = 60

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption('Hangman')
clock = pygame.time.Clock()

def draw(session, message):
    screen.fill(WHITE)
    word_display = session.display_word()
    word_surface = FONT.render(word_display, True, BLACK)
    screen.blit(word_surface, (WIDTH//2 - word_surface.get_width()//2, 100))
    attempts_surface = SMALL_FONT.render(f'Remaining attempts: {session.remaining_attempts()}', True, BLACK)
    screen.blit(attempts_surface, (20, 20))
    guessed_surface = SMALL_FONT.render(f'Guessed: {", ".join(sorted(session.guessed_letters | session.incorrect_guesses))}', True, BLACK)
    screen.blit(guessed_surface, (20, 60))
    if message:
        msg_surface = SMALL_FONT.render(message, True, (200, 0, 0))
        screen.blit(msg_surface, (WIDTH//2 - msg_surface.get_width()//2, 200))
    pygame.display.flip()

def main():
    words = load_words()
    word = choose_word(words)
    session = GameSession(word)
    message = ''
    input_letter = ''
    running = True
    while running:
        clock.tick(FPS)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.KEYDOWN:
                if session.status != 'playing':
                    if event.key == pygame.K_RETURN:
                        # Restart game
                        word = choose_word(words)
                        session = GameSession(word)
                        message = ''
                        input_letter = ''
                    continue
                if event.key == pygame.K_BACKSPACE:
                    input_letter = ''
                elif event.key == pygame.K_RETURN and input_letter:
                    message = session.guess(input_letter)
                    input_letter = ''
                elif event.unicode.isalpha() and len(event.unicode) == 1:
                    input_letter = event.unicode
        draw(session, message)
        if session.status != 'playing':
            end_msg = 'Press Enter to play again.'
            end_surface = SMALL_FONT.render(end_msg, True, (0, 100, 0))
            screen.blit(end_surface, (WIDTH//2 - end_surface.get_width()//2, 250))
            pygame.display.flip()
    pygame.quit()
    sys.exit()

if __name__ == '__main__':
    main()
