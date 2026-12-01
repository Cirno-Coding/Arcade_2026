import arcade

SCREEN_WIDTH = 900
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Perspective"


class MyGame(arcade.Window):
    def __init__(self, width, height, title, width_rect, height_rect, color_rect: tuple[int, int, int]):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.BLACK)
        self.width_rect = width_rect
        self.height_rect = height_rect
        self.color_rect = color_rect

    def on_draw(self):
        self.clear()
        for i in range(3, -1, -1):
            arcade.draw_lbwh_rectangle_filled(
                self.width // 2 - (self.width_rect - i * 40) // 2,
                20 + i * 60,
                self.width_rect - i * 40,
                self.height_rect - i * 40,
                (self.color_rect[0] - i * 20, self.color_rect[1] - i * 20, self.color_rect[2]),
            )


def setup_game(width=900, height=600, title="Perspective", width_rect=500, height_rect=300, color_rect=(192, 255, 0)):
    game = MyGame(width, height, title, width_rect, height_rect, color_rect)
    return game


def main():
    setup_game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()


if __name__ == "__main__":
    main()
