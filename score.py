def show_score(screen, font, score):
    score_surface = font.render(f"Score: {score}", True, (255, 255, 255))
    screen.blit(score_surface, (10, 10))
def show_lives(screen, font, lives):
    lives_surface = font.render(f"Lives: {lives}", True, (255, 255, 255))
    screen.blit(lives_surface, (10, 50))