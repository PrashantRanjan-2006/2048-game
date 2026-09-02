import pygame
from board import Board
from ui import UI, Button
from constants import FPS

class Game:
    def __init__(self):
        self.screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
        pygame.display.set_caption("2048 | Classic Puzzle")
        self.clock = pygame.time.Clock(); self.ui = UI(); self.board = Board()
        self.score = 0; self.best = 0; self.undo_state = None; self.popup = None; self.running = True
        self.popup_buttons = []

    def new_game(self):
        self.board.reset(); self.score = 0; self.popup = None; self.undo_state = None

    def move(self, direction):
        if self.popup: return
        before = self.board.snapshot(); changed, gained = self.board.move(direction)
        if changed:
            self.undo_state = (before, self.score); self.score += gained; self.best = max(self.best, self.score)
            if any(tile.value >= 2048 for tile in self.board.tiles.values()): self.show_win()
            elif not self.board.can_move(): self.show_game_over()

    def show_win(self):
        from ui import Button
        self.popup_buttons = [Button((0, 0, 150, 48), "CONTINUE"), Button((0, 0, 150, 48), "NEW GAME")]
        self.popup = {"title": "Excellent!", "body": "You reached 2048.", "buttons": self.popup_buttons}

    def show_game_over(self):
        from ui import Button
        self.popup_buttons = [Button((0, 0, 150, 48), "PLAY AGAIN"), Button((0, 0, 150, 48), "EXIT")]
        self.popup = {"title": "Game Over", "body": f"Final score: {self.score}", "buttons": self.popup_buttons}

    def click(self, pos):
        if self.popup:
            if self.popup_buttons[0].hit(pos): self.popup = None
            elif self.popup_buttons[1].hit(pos): self.new_game()
            return
        for index, button in enumerate(self.ui.buttons):
            if button.hit(pos):
                if index == 0: self.new_game()
                elif index == 1 and self.undo_state: self.board.restore(self.undo_state[0]); self.score = self.undo_state[1]; self.undo_state = None
                else: self.running = False

    def run(self):
        keys = {pygame.K_LEFT: "left", pygame.K_a: "left", pygame.K_RIGHT: "right", pygame.K_d: "right", pygame.K_UP: "up", pygame.K_w: "up", pygame.K_DOWN: "down", pygame.K_s: "down"}
        while self.running:
            for event in pygame.event.get():
                if event.type == pygame.QUIT: self.running = False
                elif event.type == pygame.KEYDOWN and event.key == pygame.K_ESCAPE: self.running = False
                elif event.type == pygame.KEYDOWN and event.key in keys: self.move(keys[event.key])
                elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1: self.click(event.pos)
                elif event.type == pygame.MOUSEMOTION:
                    for button in self.ui.buttons + self.popup_buttons: button.hover = button.hit(event.pos)
            self.ui.draw(self.screen, self.board, self.score, self.best, self.popup)
            pygame.display.flip(); self.clock.tick(FPS)
        pygame.quit()
