import arcade

SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
SCREEN_TITLE = "Boms"


class MyGame(arcade.Window):
    def __init__(self, width, height, title, start_radius):
        super().__init__(width, height, title)
        arcade.set_background_color(arcade.color.ASH_GREY)
        self.start_radius = start_radius

    def setup(self):
        # Список текущих значений радиусов кругов
        self.circle_radius = [self.start_radius, 0, -self.start_radius]
        # Список текущих значений цвета кругов
        self.colors = [arcade.color.WHITE, arcade.color.BLACK]
        # Скорость изменения радиусов
        self.circle_change = 1

    def on_draw(self):
        self.clear()
        for i in range(len(self.circle_radius) - 2):
            if self.circle_radius[i] > 0:
                arcade.draw_circle_filled(
                    self.width // 2, self.height // 2, self.circle_radius[i], self.colors[i % len(self.colors)]
                )
            if self.circle_radius[i + 1] > 0:
                arcade.draw_circle_filled(
                    self.width // 2,
                    self.height // 2,
                    self.circle_radius[i + 1],
                    self.colors[(i + 1) % len(self.colors)],
                )

    def on_update(self, delta_time):
        temp = []
        t = self.circle_radius[-1]
        if self.circle_radius[0] in self.circle_radius[1:]:
            temp = self.circle_radius[1:].index(self.circle_radius[0])
        for i in range(len(self.circle_radius)):
            self.circle_radius[i] += self.circle_change
        self.circle_radius += [t - self.start_radius]
        if temp:
            self.circle_radius = self.circle_radius[temp:]


def setup_game(width=800, height=600, title="Boms", start_radius=50):
    game = MyGame(width, height, title, start_radius)
    game.setup()
    return game


def main():
    setup_game(SCREEN_WIDTH, SCREEN_HEIGHT, SCREEN_TITLE)
    arcade.run()


if __name__ == "__main__":
    main()
