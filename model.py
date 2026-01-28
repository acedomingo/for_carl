from typing import Optional
from project_types import Bobbing, Bobbing, ButtonPressed, Sprite, WorldItems, TypingText
from model_types import Carl, Cloud
from npcs import NPC, Adrian, Albie, Booboo, Butchoy, ButchoySr, ButchoyJr, Peanut, MrBalls, MrBoob, Poco
from pyxel_utils import PyxelUtils 
from random import choice, randint

class Model:
    def __init__(self):
        self._starting_game_state() 

    def _starting_game_state(self):
        self._fps: int = 24
        self._width: int = 128
        self._height: int = 128
        self._is_paused: bool = False
        # self._last_npc_zone = 0

        self._carl: Carl = Carl(
            x=(self._width - 10)/2, y=-20, width=10, height=16,
            max_energy=5, energy=5,
            pet_power=1, speed=1,
            standing_on=WorldItems.GROUND,
        )
        self._poco: Poco = Poco(self._carl.x - 45, -20)

        self.butchoy: Butchoy = Butchoy(528, 72)

        self.mr_balls: MrBalls = MrBalls(880, 64)
        self.mr_boob: MrBoob = MrBoob(864, 64)

        self.peanut: Peanut = Peanut(1280,72)
        self.booboo: Booboo = Booboo(1264,72)
        
        self.butchoy_sr: ButchoySr = ButchoySr(1992,88)
        self.butchoy_jr: ButchoyJr = ButchoyJr(1976,88)
        
        self.adrian: Adrian = Adrian(1896,88)
        self.albie: Albie = Albie(1880,88)

        self._nearby_npcs: list[NPC] = []
        self._clouds: list[Cloud] = []

        self._frame_count: int = 0
        self._is_cutscene: bool = False
        self._is_title_screen: bool = True

        # Cameras
        self._world_offset = -20
        self._dx = 0
        self._bg_camera_x: float = 0
        self._bg_scroll: float = 3

        # my messages
        self._offset_checkpoints = [-20, 56, 395, 480, 743, 836, 1190, 1230, 1350, 1810]

        self._messages = [
        ["hi bb", "its me", "the controls r like", "every other game ever", "theres no objective here", "just keep walking"],
        ["i wanted to make", "a mario-type game", "but i was lowkey oopid..", "so.. we have this instead"],
        ["oh?", "who's that? :0", "it's butchoy!!", "he doesn't talk much", "but its oki", "we love him"],
        ["uh oh", "i sense evil.."],
        ["that makes sense", "its mr boob & mr balls", "it seems like they have", "matters to discuss", "go near them n press enter"],
        ["hmmm..", "i wonder whos next"],
        ["oh!", "hamo peanut & booboo", "they also have", "things to say"],
        ["its almost over", "uve had a long journey", "its time to rest"],
        ["at the end of the day", "ill always be here", "waiting", "for u to come home",],
        [ "happy 20th, carl", "i love you", ":)"]
        ]

        self._current_message_index = 0
        self._current_line_index = 0
        self.current_message = TypingText(x=0, y=32, width=0, height=0)

        # dialouge
        self._dialouge: TypingText = TypingText(x=0, y=32, width=0, height=0)
        self._dialouge_sprite: Optional[Bobbing] = None
        self._current_npc: Optional[NPC] = None

    
    def update(self, button: ButtonPressed):
        carl = self._carl
        self._bg_camera_x += self._bg_scroll
        self._frame_count += 1

        if self._is_title_screen:
            self._is_title_screen = not button.SPACE
        elif self._is_cutscene:
            pass
        else:
            self._dx = self.x_move(carl, button,)
            poco = self._poco

            if not self._can_advance_past_checkpoint():
                try:
                    self._dx = 0 if self._world_offset + self._dx >= self._offset_checkpoints[self._current_message_index] else self._dx
                except:
                    pass

            self._world_offset += self._dx if self._world_offset + self._dx > -52 else 0
            self.y_move(carl, button)
            self._update_carl_standing_on()
            self._bg_camera_x += self._dx if self._world_offset + self._dx > -52 else 0
            
            self.update_poco()
            
            # print("OFFSET", self._world_offset)
            if carl.top > self._height:
                carl.y = 0 - carl.height
                carl.jump_velocity = 0
            
            if poco.top > self._height:
                poco.y = 0 - poco.height
                poco.jump_velocity = 0

            self.cloud_handler()
            self.message_handler()
            self.dialogue_handler(button)
            self.nearby_npcs_handler()
        
    # -------------- FUNCTIONS --------------
    
    def _x_collision(self, a: Sprite, b: Sprite): 
        return a.left < b.right - self._world_offset and a.right > b.left - self._world_offset
    
    def _y_collision(self, a: Sprite, b: Sprite):
        return a.top < b.bottom  and a.bottom > b.top

    def _collision_with_carl(self, sprite: Sprite):
        carl = self._carl
        return self._x_collision(carl, sprite) and self._y_collision(carl, sprite)
    
    def _poco_collision(self):
        carl = self._carl
        poco = self._poco
        return carl.left < poco.right and carl.right > poco.left and self._y_collision(carl, poco)


    def x_move(self, carl: Carl, buttons: ButtonPressed):        
        dx = 0
        carl.is_moving = False
        
        if buttons.D:
            dx = -carl.speed
            carl.facing_right = False
            carl.is_moving = True
        if buttons.A:
            dx = carl.speed
            carl.facing_right = True
            carl.is_moving = True

        if dx != 0:
            if dx < 0:
                if PyxelUtils.block_left(carl, self._world_offset):
                    dx = 0
                    carl.is_moving = False
            else:
                if PyxelUtils.block_right(carl, self._world_offset):
                    dx = 0
                    carl.is_moving = False
        return dx

    def y_move(self, carl: Carl, buttons: ButtonPressed,):
        above = PyxelUtils.what_world_item(PyxelUtils.sprite_above(carl, self._world_offset))
        carl.is_crouching = False
        
        if buttons.SPACE and not carl.is_jumping and carl.standing_on != WorldItems.AIR and above != WorldItems.GROUND:
            carl.is_jumping = True
            carl.jump_velocity = carl.jump_power 
            carl.update_standing_on(WorldItems.AIR)
            
        if carl.is_jumping:
            carl.jump_velocity += carl.gravity
            carl.y += carl.jump_velocity

            if above == WorldItems.GROUND:
                carl.was_jumping = True
            
            if carl.jump_velocity > 0:
                carl.was_jumping = True
            return
        
        if buttons.S:
            carl.is_crouching = True
            if carl.standing_on == WorldItems.PLATFORM:
                carl.update_standing_on(WorldItems.AIR)
        
        if carl.standing_on == WorldItems.AIR:
            carl.y += 4

    def _update_carl_standing_on(self):
        carl = self._carl

        sprite_behind = PyxelUtils.what_world_item(PyxelUtils.sprite_behind(carl, self._world_offset))
        tile_type = PyxelUtils.what_world_item(PyxelUtils.below_sprite(carl, self._world_offset))
        walkable = {WorldItems.GROUND, WorldItems.PLATFORM}
        
        if carl.was_jumping and tile_type in walkable:
            carl.y = (carl.y // 8) * 8
            # print("GROUND??", self._world_offset)

            if sprite_behind == WorldItems.GROUND or sprite_behind == WorldItems.PLATFORM:
                carl.y -= 8

            carl.is_jumping = False
            carl.jump_velocity = 0
            carl.was_jumping = False
            carl.update_standing_on(tile_type)
            return
        
        if tile_type in walkable:
            carl.update_standing_on(tile_type)
        else:
            if not carl.is_jumping:
                carl.update_standing_on(WorldItems.AIR)

    def update_poco(self):
        poco = self._poco
        carl = self._carl
        
        distance_to_carl = carl.x - poco.x

        poco.is_moving = True
        if abs(distance_to_carl) < poco.follow_distance and poco.standing_on != WorldItems.AIR:
            poco.is_moving = False
        
        above_poco = PyxelUtils.sprite_above(poco, self._world_offset)
        above = PyxelUtils.what_world_item(above_poco)
        poco.x -= self._dx

        if poco.is_moving:
            poco.x += poco.speed if distance_to_carl > 0 else -poco.speed

        if poco.standing_on == WorldItems.AIR and not poco.is_jumping:
            poco.is_jumping = True
            poco.jump_velocity = poco.jump_power
        
        if (PyxelUtils.block_left(poco, self._world_offset) or PyxelUtils.block_right(poco, self._world_offset)) and poco.is_moving:
            poco.is_jumping = True
            poco.jump_velocity = poco.jump_power

        if poco.is_jumping:
            poco.jump_velocity += poco.gravity
            poco.y += poco.jump_velocity
            
            if above == WorldItems.GROUND:
                poco.was_jumping = True
            
            if poco.jump_velocity > 0:
                poco.was_jumping = True
        
        if poco.standing_on == WorldItems.AIR and not poco.is_jumping:
            poco.y += poco.gravity

        self._update_poco_standing_on()


    def _update_poco_standing_on(self):
        poco = self._poco
        sprite_behind = PyxelUtils.what_world_item(PyxelUtils.sprite_behind(poco, self._world_offset))
        tile_type = PyxelUtils.what_world_item(PyxelUtils.below_sprite(poco, self._world_offset))
        walkable = {WorldItems.GROUND, WorldItems.PLATFORM}
        
        if poco.was_jumping and tile_type in walkable:
            poco.y = (poco.y // 8) * 8

            if sprite_behind == WorldItems.GROUND or sprite_behind == WorldItems.PLATFORM:
                poco.y -= 8
            
            poco.is_jumping = False
            poco.jump_velocity = 0
            poco.was_jumping = False
            poco.update_standing_on(tile_type)
            return
        
        if tile_type in walkable:
            poco.update_standing_on(tile_type)
        else:
            if not poco.is_jumping:
                poco.update_standing_on(WorldItems.AIR)

    
    def add_cloud(self):
        cloud_size = randint(2, 3)
        cloud_speed = choice([0.75, 1.5, 2, 2.5])
        cloud_x = self._width + 10
        cloud_y = randint(0, self._height - 50)
        cloud_type = randint(0, 4)

        cloud_height = (16 if cloud_size == 0 else 8) * cloud_size
        cloud_width = 16 * cloud_size * choice([1, -1])

        match cloud_type:
            case 0:
                cloud_sprite = (16, 48)
            case 1:
                cloud_sprite = (0, 56)
            case 2:
                cloud_sprite = (0, 48)
            case 3:
                cloud_sprite = (32, 48)
            case 4:
                cloud_sprite = (32, 58)
            case _:
                cloud_sprite = (16, 48)

        new_cloud = Cloud(
            x=cloud_x,
            y=cloud_y,
            width=cloud_width,
            height=cloud_height,
            speed=cloud_speed,
            size=cloud_size,
            sprite=cloud_sprite,
            s_height=(16 if cloud_type == 0 else 8),
        )

        self._clouds.append(new_cloud)

    def reset_dialogue(self):
        self._dialouge.change_text("") 
        self._dialouge_sprite = None
        self._current_npc = None

    # HANDLERS ???

    def _can_advance_past_checkpoint(self) -> bool:
        if self._current_message_index == 0:
            return True
        
        msg_idx = self._current_message_index - 1
        
        if 0 <= msg_idx < len(self._messages):
            if not self.current_message.done:
                return False
            
            if self._current_line_index < len(self._messages[msg_idx]) - 1:
                return False
        
        return True

    def cloud_handler(self): 
        if self._frame_count % 48 == 0:
            self.add_cloud()
            self.add_cloud()
        
        for cloud in self._clouds:
            cloud.x -= cloud.speed
            cloud.x -= self._dx
        
        self._clouds = [cloud for cloud in self._clouds if cloud.right > -100]
    
    def message_handler(self):
        if self._dialouge.text:
            return

        message = self.current_message
        
        if (self._current_message_index < len(self._offset_checkpoints) and 
            self.world_offset >= self._offset_checkpoints[self._current_message_index]):
            
            if self._current_message_index < len(self._messages):
                self._current_line_index = 0
                message.change_text(self._messages[self._current_message_index][0])
            self._current_message_index += 1
        
        if not message.done:
            if not message.decrease:
                message.increase_i()
            elif message.cd <= message.max_cd:
                message.cd += 1
            else:
                message.decrease_i()
        else:
            msg_group_idx = self._current_message_index - 1
            if (msg_group_idx >= 0 and 
                msg_group_idx < len(self._messages) and
                self._current_line_index < len(self._messages[msg_group_idx]) - 1):
                
                self._current_line_index += 1
                message.change_text(self._messages[msg_group_idx][self._current_line_index])

    def dialogue_handler(self, button: ButtonPressed):
        if all([
                self._can_advance_past_checkpoint(),
                not self._dialouge.text,
                self._dialouge_sprite is None,
                self._current_npc is None,
                button.ENTER                 
            ]):
            
            for npc in self._nearby_npcs:
                if self._collision_with_carl(npc):
                    self._current_npc = npc
                    self._dialouge_sprite = Bobbing(
                        x=npc.x,
                        y=npc.y - 16,
                        width=npc.width,
                        height=npc.height,
                        sprite=npc.head_sprite,
                    )
                    self._dialouge.change_text(npc.dialogue[npc.dialogue_index])
                    # print(self._dialouge.text)
                    break

            if not self._current_npc:
                poco = self._poco
                if self._poco_collision():
                    self._current_npc = poco
                    self._dialouge_sprite = Bobbing(
                        x=poco.x,
                        y=poco.y - 16,
                        width=16,
                        height=16,
                        sprite=poco.head_sprite,
                    )
                    self._dialouge.change_text(poco.dialogue[poco.dialogue_index])
                    

        if self._dialouge and not self._dialouge.done:
            if not self._dialouge.decrease:
                self._dialouge.increase_i()
            elif self._dialouge.cd <= self._dialouge.max_cd:
                self._dialouge.cd += 1
                if button.ENTER:
                    self._dialouge.cd = self._dialouge.max_cd
            else:
                self._dialouge.decrease_i()
        elif self._dialouge.done and self._current_npc:
            self._current_npc.increment_index()
            self.reset_dialogue()

    def nearby_npcs_handler(self):
        # current_zone = self._world_offset // 300  # Example: update less frequently
    
        # if hasattr(self, '_last_npc_zone') and self._last_npc_zone == current_zone:
        #     return
        
        # self._last_npc_zone = current_zone

        npcs: list[NPC] = []
        if self._world_offset <= 700:
            npcs = [self.butchoy,]
        elif self._world_offset <= 1000:
            npcs = [self.mr_boob, self.mr_balls]
        elif self._world_offset <= 1370:
            npcs = [self.peanut, self.booboo]
        elif self._world_offset <= 1750:
            pass
        else:
            npcs = [self.butchoy_sr, self.butchoy_jr, self.adrian, self.albie]

        self._nearby_npcs = npcs

    # =============== PROPERTIES ================

    @property
    def poco(self) -> Poco:
        return self._poco

    @property
    def fps(self) -> int:
        return self._fps
    
    @property
    def bg_camera_x(self) -> float:
        return self._bg_camera_x

    @property
    def carl(self) -> Carl:
        return self._carl
    
    @property
    def world_offset(self) -> float:
        return self._world_offset
    
    @property
    def clouds(self) -> list[Cloud]:
        return self._clouds
    
    @property 
    def frame_count(self) -> int:
        return self._frame_count
    
    @property
    def title_screen(self) -> bool:
        return self._is_title_screen
    
    @property
    def sky_text(self) -> TypingText:
        return self.current_message
    
    @property
    def nearby_npcs(self) -> list[NPC]:
        return self._nearby_npcs