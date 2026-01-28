from dataclasses import dataclass
from typing import Protocol, Tuple
from enum import Enum, auto

class UpdateHandler(Protocol):
    def update(self):
        ...

class DrawHandler(Protocol):
    def draw(self):
        ...

# FOR GAME

class WorldItems(Enum):
    AIR = auto()
    GROUND = auto()
    PLATFORM = auto()

class SFX(Enum):
    JUMP = 0
    WALKING = 1
    HIT_GROUND = 8

@dataclass
class ButtonPressed:
    D: bool = False
    A: bool = False
    S: bool = False
    SPACE: bool = False
    ENTER: bool = False

@dataclass
class Sprite:
    x: float
    y: float
    width: float
    height: float

    @property
    def top(self) -> float:
        return self.y
 
    @property
    def bottom(self) -> float:
        return self.y + self.height
 
    @property
    def left(self) -> float:
        return self.x
 
    @property
    def right(self) -> float:
        return self.x + self.width
    
    @property
    def xcenter(self) -> float:
        return (self.right + self.left)/2
    
    @property
    def ycenter(self) -> float:
        return (self.top + self.bottom)/2

@dataclass
class Bobbing(Sprite):
    up: bool = True
    max_interval: float = 0.5
    interval: float = 0.05
    curr: float = 0.0
    sprite: tuple[int, int] = (0, 0)

    def update_y(self):
        self.y += self.curr * (1 if self.up else -1)
        self.curr += self.interval

        if self.curr > self.max_interval:
            self.curr = 0.0
            self.up = not self.up

@dataclass
class Text(Bobbing):
    text: str = ""

    @property
    def length(self) -> int:
        return len(self.text)
    
    @property
    def center_text(self):
        return (128 - 4 * len(self.text))/2
    
    @property
    def rect_dimensions(self): # width, height
        return (4 * len(self.text) + 8, 10)
    
    @property
    def rect_locations(self): # x, y
        return ((128 - 4 * len(self.text) - 8)/2, self.y - 2)

@dataclass
class TypingText(Text):
    curr_i: int = 0
    curr_text: str = ""
    decrease: bool = False
    cd: int = 0
    max_cd: int = 24 * 4
    done: bool = True

    @property
    def length(self) -> int:
        return len(self.text)
    
    @property
    def text_width(self):
        return 4 * (self.curr_i + 1)

    @property
    def center_text(self):
        # Text should be centered within the box, not within the screen
        box_x = (128 - 4 * (self.curr_i) - 8) / 2
        return box_x + 4  # 4 pixels padding from left edge of box

    @property
    def rect_dimensions(self): # type: ignore
        return ((4 * (self.curr_i)) + 8, 10) if self.curr_i > 0 else (0, 0)

    @property
    def rect_locations(self):
        return ((128 - 4 * (self.curr_i) - 8) / 2, self.y - 2)
    
    def increase_i(self):
        self.curr_i += 1
    
        if self.curr_i <= len(self.text):
            self.curr_text = self.text[:self.curr_i]
        else:
            self.curr_i -= 1
            self.decrease = True

    def decrease_i(self):
        self.curr_i -= 1

        if self.curr_i > -1:
            self.curr_text = self.text[:self.curr_i]
        else:
            self.curr_i += 1
            self.decrease = False
            self.done = True

    def change_text(self, new: str):
        self.text = new
        self.curr_i = 0
        self.curr_text = ""
        self.done = False
        self.decrease = False
        self.cd = 0

class PocoInfo(Protocol):
    @property
    def x(self) -> float:
        ...
 
    @property
    def y(self) -> float:
        ...
 
    @property
    def width(self) -> float:
        ...

    @property
    def height(self) -> float:
        ...
    
    @property
    def facing_right(self) -> bool:
        ...
    
    @property
    def current_sprite(self) -> Tuple[int, int]:
        ...
    
    @property
    def is_moving(self) -> bool:
        ...
        
class WorldInfo(Protocol):
    @property
    def width(self) -> float:
        ...

    @property
    def height(self) -> float:
        ...

    @property
    def x(self) -> float:
        ...

    @property
    def y(self) -> float:
        ...

class NPCInfo(Protocol):
    @property
    def x(self) -> float:
        ...
 
    @property
    def y(self) -> float:
        ...
 
    @property
    def width(self) -> float:
        ...

    @property
    def height(self) -> float:
        ...

    @property
    def sprite(self) -> tuple[int, int]:
        ...
    
    @property
    def dialogue(self) -> list[str]:
        ...

    @property
    def head_sprite(self) -> tuple[int, int]:
        ...
    
    @property 
    def dialouge_color(self) -> int:
        ...

    @property
    def colkey(self) -> int:
        ...

    @property
    def facing_right(self) -> bool:
        ... 

class CarlInfo(Protocol):
    @property
    def x(self) -> float:
        ...
 
    @property
    def y(self) -> float:
        ...
 
    @property
    def width(self) -> float:
        ...

    @property
    def height(self) -> float:
        ...

    @property
    def speed(self) -> float:
        ...

    @property
    def facing_right(self) -> bool:
        ...
        
    @property
    def current_sprite(self) -> Tuple[int, int]:
        ...

    @property
    def is_moving(self) -> bool:
        ...

class CloudInfo(Protocol):
    @property
    def x(self) -> float:
        ...
 
    @property
    def y(self) -> float:
        ...
 
    @property
    def width(self) -> float:
        ...

    @property
    def height(self) -> float:
        ...
    
    @property
    def speed(self) -> float:
        ...

    @property
    def size(self) -> float:
        ...

    @property
    def sprite(self) -> Tuple[int, int]:
        ...

    @property
    def s_width(self) -> int:
        ...
    
    @property
    def s_height(self) -> int:
        ...