from typing import Sequence
import pyxel
from project_types import  CarlInfo, CloudInfo, NPCInfo, PocoInfo, TypingText, UpdateHandler, DrawHandler, Bobbing, Text
  
class View:
    def __init__(self, width: int, height: int):
        self._width = width
        self._height = height
        
        self._music_started = False

        # FOR TITLE_SCREENS
        # this is gonna be so hardcoded
        LETTERS = { # (u, v), w, h
            "F": ((8, 128), 32, 40),
            "o": ((40, 144), 32, 24),
            "r": ((56, 80), 32, 40),
            "C": ((0, 72), 32, 48),
            "a": ((32, 80), 24, 40),
            "l": ((96, 72), 24, 48)
        }

        self.for_carl: list[Bobbing] = [
            # "For" letters - top row
            Bobbing(
                x=24,  # F
                y=8,
                width=LETTERS["F"][1],
                height=LETTERS["F"][2],
                up=False,
                sprite=LETTERS["F"][0]
            ),
            Bobbing(
                x=45,  # o
                y=24,
                width=LETTERS["o"][1],
                height=LETTERS["o"][2],
                sprite=LETTERS["o"][0]
            ),
            Bobbing(
                x=72,  # r
                y=16,
                width=LETTERS["r"][1],
                height=LETTERS["r"][2],
                sprite=LETTERS["r"][0],
                up=False
            ),
            
            # "Carl" letters - bottom row (tighter spacing)
            Bobbing(
                x=10,  #  C
                y=45,  
                width=LETTERS["C"][1],
                height=LETTERS["C"][2],
                sprite=LETTERS["C"][0],
            ),
            Bobbing(
                x=40,  # a
                y=48,  
                width=LETTERS["a"][1],
                height=LETTERS["a"][2],
                sprite=LETTERS["a"][0],
                up=False
            ),
            Bobbing(
                x=58,  # r
                y=56, 
                width=LETTERS["r"][1],
                height=LETTERS["r"][2],
                sprite=LETTERS["r"][0],
            ),
            Bobbing(
                x=88,  # l
                y=40, 
                width=LETTERS["l"][1],
                height=LETTERS["l"][2],
                sprite=LETTERS["l"][0],
                up=False
            )
        ]
        self.title_text = Text(x=0, y=104, width=0, height=0, text="Press [SPACE]", up=False)

        # SFX COOLDOWNS
        self._walk_cd: int = 0
        self._jump_cd: int = 0
        self._hit_ground_cd: int = 0

        
    def start(self, fps: int, update_handler: UpdateHandler, draw_handler: DrawHandler):
        pyxel.init(self._width, self._height, fps=fps, title="For: Carl")
        pyxel.load("resources.pyxres")

        pyxel.run(update_handler.update, draw_handler.draw)

    def clear_screen(self):
        pyxel.cls(0)

    # =============== DRAWING ================

    def draw_background(self, offset_x: float = 0):        
        wrapped_x = offset_x % 128
        pyxel.bltm(-wrapped_x, 0, 1, 0, 0, 128, 128)
        if wrapped_x > 0:
            pyxel.bltm(128 - wrapped_x, 0, 1, 0, 0, 128, 128)

    def draw_ground(self, off_set_x: float = 0):
        pyxel.bltm(0, 0, 0, 0 + off_set_x, 0, 128, 128, colkey=0)

    def draw_carl(self, carl: CarlInfo):
        sprite_x, sprite_y = carl.current_sprite
        
        sprite_width = carl.width
        sprite_height = carl.height
        
        pyxel.blt(
                carl.x, carl.y,  
                0,                   
                sprite_x, sprite_y,  
                (sprite_width if carl.facing_right else -sprite_width), sprite_height,
                colkey=6             
            )
    
    def draw_poco(self, poco: PocoInfo):
        sprite_x, sprite_y = poco.current_sprite
        
        pyxel.blt(
            poco.x, poco.y,
            0,  
            sprite_x, sprite_y,
            (poco.width if poco.facing_right else -poco.width), poco.height,
            colkey=6
        )

    def draw_clouds(self, clouds: Sequence[CloudInfo]):
        for cloud in clouds:
            pyxel.blt(
                cloud.x, cloud.y,
                1,
                cloud.sprite[0], cloud.sprite[1],
                cloud.s_width, cloud.s_height,
                colkey=12, scale=cloud.size
            )

    def draw_npcs(self, npcs: Sequence[NPCInfo], world_offset: float):
        for npc in npcs:
            u, v = npc.sprite
            pyxel.blt(
                npc.x - world_offset, npc.y,
                0,
                u, v,
                (-npc.width if npc.x - world_offset <= 59 else npc.width), npc.height,
                colkey=npc.colkey
            )

    def draw_text(self, text: TypingText):
        rectx, recty = text.rect_locations
        rectw, recth = text.rect_dimensions

        x, y = text.center_text, text.y

        pyxel.rect(rectx, recty, rectw, recth, 5)
        pyxel.text(x, y, text.curr_text, 7)

        text.update_y()

    # ============== FOR TITLE SCREEN ==================

    def draw_for_carl(self):
        for letter in self.for_carl:
            x, y, w, h = letter.x, letter.y, letter.width, letter.height
            u, v = letter.sprite
            pyxel.blt(x, y, 1, u, v, w, h, colkey=12)
            letter.update_y()

    def draw_title_text(self):
        rectx, recty = self.title_text.rect_locations
        rectw, recth = self.title_text.rect_dimensions

        x, y = self.title_text.center_text, self.title_text.y
        text = self.title_text.text

        pyxel.rect(rectx, recty, rectw, recth, 5)
        pyxel.text(x, y, text, 7)

        self.title_text.update_y()

    def draw_dialouge(self, text: TypingText, sprite: Bobbing | None, npc: NPCInfo | None):
        if text and sprite and npc:
            rectx, recty = text.rect_locations
            rectw, recth = text.rect_dimensions
            
            if rectw and recth:
                rectx += 4
                x, y = text.center_text + 4, text.y
                u, v = sprite.sprite

                pyxel.rect(rectx, recty, rectw, recth, npc.dialouge_color)
                pyxel.text(x, y, text.curr_text, 7)
                pyxel.blt(
                    rectx - 13, recty - 4,
                    0,
                    u, v,
                    16, 16,
                    colkey=npc.colkey,
                )

                text.update_y()
                sprite.update_y()

    

    # ============== SFX ===============
   
    def play_music(self):
        if not self._music_started:
            pyxel.playm(0, loop=True)
            self._music_started = True
        
    # =============== INPUTS ================

    def is_going_left(self):
        return pyxel.btn(pyxel.KEY_A) or pyxel.btn(pyxel.KEY_LEFT)
    
    def is_going_down(self):
        return pyxel.btn(pyxel.KEY_S) or pyxel.btn(pyxel.KEY_DOWN)
    
    def is_going_right(self):
        return pyxel.btn(pyxel.KEY_D) or pyxel.btn(pyxel.KEY_RIGHT)
    
    def press_space(self):
        return pyxel.btn(pyxel.KEY_SPACE) or pyxel.btn(pyxel.KEY_UP)
    
    def press_enter(self):
        return pyxel.btnr(pyxel.KEY_RETURN)
    