from dataclasses import dataclass
from enum import Enum
from typing import Tuple
from project_types import Sprite, WorldItems

class Direction(Enum):
    UP = (0, 1)
    DOWN = (0, -1)
    LEFT = (1, 0)
    RIGHT = (-1, 0)

@dataclass
class SFXHandler:
    ...    

@dataclass
class World:
    width: float
    height: float
    x: float
    y: float

    @property
    def top(self):
        return self.y
 
    @property
    def bottom(self):
        return self.y + self.height
 
    @property
    def left(self):
        return self.x
 
    @property
    def right(self):
        return self.x + self.width
    
    @property
    def center(self):
        return self.x + self.width/2

@dataclass
class Cloud(Sprite):
    speed: float
    size: float
    sprite: tuple[int, int]
    s_width: int = 16
    s_height: int = 8

    
@dataclass
class Carl(Sprite):
    max_energy: int
    energy: int
    pet_power: int
    speed: float
    standing_on: WorldItems

    can_drain_energy: bool = True   
    facing_right: bool = True
    is_moving: bool = False
    animation_frame: int = 0
    
    # Sprite coordinates
    STANDING_SPRITE = (0, 64)
    WALKING_CYCLE = ((11, 64), (0, 64), (22, 64), (0, 64))
    JUMPING_SPRITE = (33, 64)
    CROUCHING_SPRITE = (44, 64)
    CROUCHING_CYCLE = ((55, 64), (44, 64), (66, 64), (44, 64))

    # jumping
    jump_velocity: int = 0
    gravity: int = 1
    jump_power: int = -10  # Negative because up is usually negative Y
    is_jumping: bool = False
    was_jumping: bool = False
    is_crouching: bool = False

    @property
    def is_eeping(self):
        return self.energy <= 0
    
    @property
    def current_sprite(self) -> Tuple[int, int]:
        if self.is_jumping or self.standing_on == WorldItems.AIR:
            self.animation_frame = 0
            return self.JUMPING_SPRITE
        elif self.is_crouching and self.is_moving:
            self.animation_frame += 1
            return self.CROUCHING_CYCLE[(self.animation_frame // 6) % 4]
        elif self.is_crouching:
            self.animation_frame = 0
            return self.CROUCHING_SPRITE
        elif self.is_moving:
            self.animation_frame += 1
            return self.WALKING_CYCLE[(self.animation_frame // 6) % 4]
        else:
            self.animation_frame = 0
            return self.STANDING_SPRITE
    
    def drain_energy(self, amount: int):
        if self.can_drain_energy and not self.is_eeping:
            self.energy = max(0, self.energy - amount)

    def update_standing_on(self, world_items: WorldItems):
        self.standing_on = world_items

@dataclass
class Poco(Sprite):
    # Movement
    speed: float = 1
    follow_distance: float = 20  # How far behind Carl before Poco starts moving
    
    # Physics
    gravity: float = 1.0
    jump_power: float = -10
    jump_velocity: float = 0
    is_jumping: bool = False
    was_jumping: bool = False
    standing_on: WorldItems = WorldItems.AIR
    
    # Visuals
    is_moving: bool = False
    
    # Animation
    WALKING_CYCLE = ((0, 192), (48, 192), (0, 192), (64, 192))
    IDLE_CYCLE = ((0, 192), (16, 192), (32, 192), (16, 192))
    animation_frame: int = 0
    
    def update_standing_on(self, item: WorldItems):
        self.standing_on = item

    def increment_animation(self):
        if self.animation_frame < 4444:
            self.animation_frame += 1
        else:
            self.animation_frame = 0
    
    @property
    def facing_right(self) -> bool:
        if self.x > 59:
            return False 
        return True

    @property
    def current_sprite(self) -> tuple[int, int]:
        self.increment_animation()
        
        if self.is_moving:
            frame = (self.animation_frame // 6) % 4
            return self.WALKING_CYCLE[frame]
        elif self.is_jumping or self.standing_on == WorldItems.AIR:
            return (80, 192)
        else:
            frame = (self.animation_frame // 3) % 4
            return self.IDLE_CYCLE[frame]
        
    
