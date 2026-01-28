from dataclasses import dataclass
from project_types import Sprite, WorldItems


@dataclass
class NPC(Sprite):
    dialogue: list[str]
    head_sprite: tuple[int, int]
    dialouge_color: int

    colkey: int = 0
    dialogue_index: int = 0

    @property
    def facing_right(self) -> bool:
        if self.x > 59:
            return False 
        return True

    @property
    def sprite(self) -> tuple[int, int]:
        ...

    def increment_index(self):
        if self.dialogue_index < len(self.dialogue) - 1:
            self.dialogue_index += 1
        else:
            self.dialogue_index = 0

@dataclass
class ButchoySr(NPC):
    def __init__(self, x_coord: float, y_coord: float):
        super().__init__(
            x=x_coord,
            y=y_coord,
            width=16,
            height=16,
            dialogue=[
                "epy...",
                "honkk mimimiw",
                "zzzz",
                "ZzzZzzz",
                "mwant cuddle.."
            ],
            head_sprite=(80, 96),
            dialouge_color=2
        )

    @property
    def sprite(self) -> tuple[int, int]:
        return (0, 176)

@dataclass
class ButchoyJr(NPC):
    def __init__(self, x_coord: float, y_coord: float):
        super().__init__(
            x=x_coord,
            y=y_coord,
            width=16,
            height=16,
            dialogue=[
                "hamooo",
                "butchoy sr eeping",
                "amishuuu",
                "renegade renegade",
                "why dont u say soo",
            ],
            head_sprite=(112, 96),
            dialouge_color=2
        )

    @property
    def sprite(self) -> tuple[int, int]:
        return (16, 176)

@dataclass
class Peanut(NPC):
    def __init__(self, x_coord: float, y_coord: float):
        super().__init__(
            x=x_coord,
            y=y_coord,
            width=16,
            height=16,
            dialogue=[
                "hamooo am peanut",
                "i hate poops",
                "rawrrrr :b",
                "i kiss booboo"
            ],
            head_sprite=(96, 96),
            dialouge_color=5
        )

    @property
    def sprite(self) -> tuple[int, int]:
        return (32, 48)

@dataclass
class Butchoy(NPC):
    def __init__(self, x_coord: float, y_coord: float):
        super().__init__(
            x=x_coord,
            y=y_coord,
            width=16,
            height=16,
            dialogue=[
                "quack",
                "quack quack quack",
                "quaaaack"
            ],
            head_sprite=(224, 96),
            dialouge_color=9
        )

    @property
    def sprite(self) -> tuple[int, int]:
        return (0, 160)

@dataclass
class Booboo(NPC):
    def __init__(self, x_coord: float, y_coord: float):
        super().__init__(
            x=x_coord,
            y=y_coord,
            width=16,
            height=16,
            dialogue=[
                "hamooo am booboo",
                "mwah peanut",
                "hapy birday :3"
            ],
            head_sprite=(128, 96),
            dialouge_color=9
        )

    @property
    def sprite(self) -> tuple[int, int]:
        return (0, 48)

@dataclass
class MrBoob(NPC):
    def __init__(self, x_coord: float, y_coord: float):
        super().__init__(
            x=x_coord,
            y=y_coord,
            width=16,
            height=16,
            dialogue=[
                "bonjour",
                "mah style in 3 words",
                "50% anghel 50% diabla",
                "100% me",
                "balls mi amour",
                "i want hamburgesa.."
            ],
            head_sprite=(144, 96),
            dialouge_color=8
        )
    
    @property
    def sprite(self) -> tuple[int, int]:
        return (0, 128)

@dataclass
class MrBalls(NPC):
    def __init__(self, x_coord: float, y_coord: float):
        super().__init__(
            x=x_coord,
            y=y_coord,
            width=16,
            height=16,
            dialogue=[
                "aye Bb",
                "mr bawb my boyfrend",
                "scottish gibberish"
            ],
            head_sprite=(160, 96),
            dialouge_color=9
        )
    
    @property
    def sprite(self) -> tuple[int, int]:
        return (16, 128)

@dataclass
class Adrian(NPC):
    def __init__(self, x_coord: float, y_coord: float):
        super().__init__(
            x=x_coord,
            y=y_coord,
            width=10,
            height=16,
            dialogue=[
                "hi bb",
                "happy birthdayy",
                "i love u sosomuch",
                "mwahhhhh :*",
                "nap date?",
                "i hope u enjoyed thiss",
                "mishuu"
            ],
            head_sprite=(0, 96),
            dialouge_color=3,
            colkey=6
        )
    
    animation_frame: int = 0

    def increment_animation(self):
        if self.animation_frame < 4444:
            self.animation_frame += 1
        else:
            self.animation_frame = 0 

    @property
    def sprite(self) -> tuple[int, int]:
        self.increment_animation()
        return (12, 80) if self.animation_frame % 72 == 0 else (0, 80)

@dataclass
class Albie(NPC):
    def __init__(self, x_coord: float, y_coord: float):
        super().__init__(
            x=x_coord,
            y=y_coord,
            width=16,
            height=16,
            dialogue=[
                "bork bork bork bork",
                "am superfaty fatfat",
                "woof woof",
                "chiken..",
                "rurururururu",
                "wamt belly rub.."
            ],
            head_sprite=(192, 96),
            dialouge_color=4,
            colkey=0
        )
    
    IDLE_CYCLE = ((96, 192), (112, 192), (128, 192), (112, 192))
    animation_frame: int = 0

    def increment_animation(self):
        if self.animation_frame < 4444:
            self.animation_frame += 1
        else:
            self.animation_frame = 0
    
    @property
    def sprite(self) -> tuple[int, int]:
        frame = (self.animation_frame // 3) % 4
        self.increment_animation()
        return self.IDLE_CYCLE[frame]
    

@dataclass
class Poco(NPC):
    # Movement
    speed: float = 1
    follow_distance: float = 20  # How far behind Carl before Poco starts moving
    
    # Physics
    gravity: float = 1.0
    jump_power: float = -10
    jump_velocity: float = 0
    is_jumping: bool = False
    was_jumping: bool = False
    standing_on: WorldItems = WorldItems.GROUND
    
    # Visuals
    is_moving: bool = False
    
    # Animation
    WALKING_CYCLE = ((0, 192), (48, 192), (0, 192), (64, 192))
    IDLE_CYCLE = ((0, 192), (16, 192), (32, 192), (16, 192))
    animation_frame: int = 0

    def __init__(self, x_coord: float, y_coord: float):
        super().__init__(
            x=x_coord,
            y=y_coord,
            width=16,
            height=16,
            dialogue=[
                "bork bork",
                "woof (luvu)",
                "chimken",
                "bork bork bork",
                "ruff ruff (hapy bdey)"
            ],
            head_sprite=(176, 96),
            dialouge_color=3,
            colkey=0
        )
    
    def update_standing_on(self, item: WorldItems):
        self.standing_on = item

    def increment_animation(self):
        if self.animation_frame < 4444:
            self.animation_frame += 1
        else:
            self.animation_frame = 0
    
    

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
