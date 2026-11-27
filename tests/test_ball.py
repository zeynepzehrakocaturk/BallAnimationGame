"""Regression tests for motion, boundary collisions, and selection reset."""
import os
import unittest
from unittest.mock import patch

os.environ.setdefault("SDL_VIDEODRIVER", "dummy")
os.environ.setdefault("SDL_AUDIODRIVER", "dummy")

import pygame

from ball_animation.ball import Top
from ball_animation.main import main


class BallMotionTests(unittest.TestCase):
    def setUp(self):
        self.area = pygame.Rect(0, 0, 300, 200)
        self.ball = Top(100, 100, 10, (255, 0, 0))
        self.ball.hiz_x = 4
        self.ball.hiz_y = 3

    def test_paused_ball_does_not_move(self):
        self.ball.guncelle(self.area)
        self.assertEqual((self.ball.x, self.ball.y), (100, 100))

    def test_running_ball_moves(self):
        self.ball.hareket_ediyor = True
        self.ball.guncelle(self.area)
        self.assertEqual((self.ball.x, self.ball.y), (104, 103))

    def test_right_and_bottom_collisions_clamp_position_and_reverse_velocity(self):
        self.ball.x = 289
        self.ball.y = 189
        self.ball.hareket_ediyor = True
        self.ball.guncelle(self.area)
        self.assertEqual((self.ball.x, self.ball.y), (290, 190))
        self.assertEqual((self.ball.hiz_x, self.ball.hiz_y), (-4, -3))

    def test_speed_increase_preserves_direction(self):
        self.ball.hiz_x = -4
        self.ball.hizlan(0.5)
        self.assertEqual(self.ball.hiz_x, -6)
        self.assertEqual(self.ball.hiz_y, 4.5)


class SelectionTests(unittest.TestCase):
    @staticmethod
    def click(pos):
        return pygame.event.Event(pygame.MOUSEBUTTONDOWN, pos=pos, button=1)

    def run_events(self, events):
        events.append(pygame.event.Event(pygame.QUIT))
        with patch("ball_animation.main.pygame.event.get", return_value=events):
            with patch("ball_animation.main.Top") as ball:
                try:
                    main()
                finally:
                    pygame.quit()
                return ball

    def test_size_and_color_create_a_ball(self):
        ball = self.run_events([self.click((80, 650)), self.click((350, 650))])
        ball.assert_called_once()

    def test_reset_clears_pending_size_before_color_selection(self):
        ball = self.run_events([
            self.click((80, 650)),
            self.click((320, 760)),
            self.click((350, 650)),
        ])
        ball.assert_not_called()


if __name__ == "__main__":
    unittest.main()
