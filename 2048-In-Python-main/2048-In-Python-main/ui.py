import math
import time
import pygame
from constants import *

class Button:
    def __init__(self, rect, label, color=WHITE):
        self.rect, self.label, self.color = pygame.Rect(rect), label, color
        self.hover = False

    def draw(self, surface, fonts):
        color = (255, 246, 218) if self.hover else self.color
        pygame.draw.rect(surface, (180, 106, 82), self.rect.move(0, 4), border_radius=12)
        pygame.draw.rect(surface, color, self.rect, border_radius=12)
        text = fonts["button"].render(self.label, True, TEXT)
        surface.blit(text, text.get_rect(center=self.rect.center))

    def hit(self, pos): return self.rect.collidepoint(pos)

class UI:
    def __init__(self):
        self.fonts = {"title": pygame.font.SysFont(FONT_NAME, 84, bold=True), "score": pygame.font.SysFont(FONT_NAME, 22, bold=True), "button": pygame.font.SysFont(FONT_NAME, 20, bold=True), "small": pygame.font.SysFont(FONT_NAME, 18), "tile": pygame.font.SysFont(FONT_NAME, 58, bold=True)}
        self.board_size = 0
        self.board_x = 0
        self.board_y = 0
        self.cell_size = 0
        self.buttons = [Button((0, 0, 160, 52), "NEW GAME"), Button((0, 0, 140, 52), "UNDO"), Button((0, 0, 140, 52), "EXIT")]

    def layout(self, size, popup_buttons=None):
        width, height = size
        self.board_size = min(width - 48, height - 280)
        self.board_size = max(320, self.board_size)
        self.board_x = (width - self.board_size) // 2
        self.board_y = min(245, max(190, height - self.board_size - 24))
        self.cell_size = (self.board_size - GAP * (GRID_SIZE + 1)) // GRID_SIZE
        button_y = self.board_y - 76
        total_width = 472
        button_x = (width - total_width) // 2
        for button, x in zip(self.buttons, (button_x, button_x + 176, button_x + 332)):
            button.rect.topleft = (x, button_y)
        if popup_buttons:
            popup_y = self.board_y + self.board_size // 2 + 100
            popup_x = (width - 320) // 2
            popup_buttons[0].rect.topleft = (popup_x, popup_y)
            popup_buttons[1].rect.topleft = (popup_x + 170, popup_y)

    def tile_rect(self, row, col, inset=0):
        x = self.board_x + GAP + col * (self.cell_size + GAP) + inset
        y = self.board_y + GAP + row * (self.cell_size + GAP) + inset
        return pygame.Rect(x, y, self.cell_size - inset * 2, self.cell_size - inset * 2)

    def draw(self, surface, board, score, best, popup=None):
        self.layout(surface.get_size(), popup["buttons"] if popup else None)
        surface.fill(WINDOW_BG)
        for y in range(0, surface.get_height(), 42):
            pygame.draw.line(surface, (242, 233, 219), (0, y), (surface.get_width(), y), 1)
        title = self.fonts["title"].render("2048", True, TEXT)
        surface.blit(title, (self.board_x, max(20, self.board_y - 200)))
        score_x = self.board_x + self.board_size - 310
        for card_index, (x, label, value) in enumerate(((score_x, "SCORE", score), (score_x + 165, "BEST", best))):
            pygame.draw.rect(surface, (38, 86, 84), (x, 66, 145, 68), border_radius=10)
            pygame.draw.rect(surface, CARD if card_index == 0 else CARD_ALT, (x, 62, 145, 68), border_radius=10)
            caption = self.fonts["small"].render(label, True, (226, 248, 233))
            number = self.fonts["score"].render(f"{value:04d}", True, WHITE)
            surface.blit(caption, caption.get_rect(center=(x + 72, 87)))
            surface.blit(number, number.get_rect(center=(x + 72, 113)))
        subtitle = self.fonts["small"].render("Join the tiles, reach 2048.", True, MUTED)
        surface.blit(subtitle, (self.board_x, self.board_y - 110))
        for button in self.buttons: button.draw(surface, self.fonts)
        pygame.draw.rect(surface, ACCENT_DARK, (self.board_x, self.board_y + 6, self.board_size, self.board_size), border_radius=18)
        pygame.draw.rect(surface, BOARD_BG, (self.board_x, self.board_y, self.board_size, self.board_size), border_radius=18)
        for row in range(GRID_SIZE):
            for col in range(GRID_SIZE):
                pygame.draw.rect(surface, EMPTY, self.tile_rect(row, col), border_radius=12)
        now = time.monotonic()
        for tile in board.tiles.values():
            age = min(1.0, max(0.0, now - tile.born))
            scale = 0.72 + 0.28 * min(1, age * 7)
            if tile.scale < 1.0:
                scale = 1.0 + 0.12 * max(0.0, 1.0 - age * 7)
            rect = self.tile_rect(tile.row, tile.col)
            if scale < 1:
                inset = int((rect.width * (1 - scale)) / 2); rect = rect.inflate(-inset * 2, -inset * 2)
            pygame.draw.rect(surface, (90, 67, 61), rect.move(0, 4), border_radius=12)
            pygame.draw.rect(surface, TILE_COLORS.get(tile.value, (60, 58, 50)), rect, border_radius=12)
            color = TEXT if tile.value <= 4 else WHITE
            size = 58 if tile.value < 100 else 48 if tile.value < 1000 else 38
            font = pygame.font.SysFont(FONT_NAME, size, bold=True)
            text = font.render(str(tile.value), True, color)
            surface.blit(text, text.get_rect(center=rect.center))
        if popup: self.draw_popup(surface, popup)

    def draw_popup(self, surface, popup):
        overlay = pygame.Surface(surface.get_size(), pygame.SRCALPHA); overlay.fill((75, 64, 55, 170)); surface.blit(overlay, (0, 0))
        panel_width = min(self.board_size - 40, 560)
        panel = pygame.Rect((surface.get_width() - panel_width) // 2, self.board_y + self.board_size // 2 - 140, panel_width, 280)
        pygame.draw.rect(surface, (250, 248, 239), panel, border_radius=16)
        heading = self.fonts["title"].render(popup["title"], True, ACCENT)
        surface.blit(heading, heading.get_rect(center=(panel.centerx, panel.top + 65)))
        body = self.fonts["small"].render(popup["body"], True, TEXT)
        surface.blit(body, body.get_rect(center=(panel.centerx, panel.top + 135)))
        for button in popup["buttons"]: button.draw(surface, self.fonts)
