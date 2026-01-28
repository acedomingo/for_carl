from model import Model
from view import View

from project_types import ButtonPressed, SFX

class Controller:
    def __init__(self, model: Model, view: View):
        self._model = model
        self._view = view
 
    def start(self):
        self._view.start(self._model.fps, self, self)
 
    def update(self):
        buttons = ButtonPressed(
            self._view.is_going_left(),
            self._view.is_going_right(),
            self._view.is_going_down(),
            self._view.press_space(),
            self._view.press_enter()
        )
        self._model.update(buttons)
 
    def draw(self):
        self._view.play_music()
        self._view.clear_screen()
        self._view.draw_background(self._model.bg_camera_x)

        if self._model.title_screen:
            self._view.draw_for_carl()
            self._view.draw_title_text()
        else:
            self._view.draw_clouds(self._model.clouds)
            self._view.draw_ground(self._model.world_offset)
            self._view.draw_text(self._model.sky_text)
            self._view.draw_dialouge(
                self._model._dialouge,
                self._model._dialouge_sprite,
                self._model._current_npc,
            )
            self._view.draw_npcs(self._model.nearby_npcs, self._model.world_offset)
            self._view.draw_carl(self._model.carl)
            self._view.draw_poco(self._model.poco)