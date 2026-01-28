from typing import Tuple
import pyxel
from project_types import Sprite, WorldItems


class PyxelUtils:
    
    @staticmethod
    def get_tile_at(tile_x: int, tile_y: int) -> Tuple[int, int]:
        try:
            return pyxel.tilemaps[0].pget(tile_x, tile_y)
        except:
            return (0, 0)
    
    @staticmethod
    def what_world_item(tile_coords: Tuple[int, int]) -> WorldItems:
        u, v = tile_coords
        u *= 8
        v *= 8
        if 16 <= v <= 40:
            return WorldItems.GROUND
        if 0 <= u <= 8 and 112 <= v <= 120:
            return WorldItems.PLATFORM
        return WorldItems.AIR
    
    @staticmethod
    def below_sprite(sprite: Sprite, offset_x: float) -> Tuple[int, int]:
        feet_x = offset_x + int(sprite.xcenter)
        feet_y = sprite.bottom
        
        tile_x = int(feet_x // 8)
        tile_y = int(feet_y // 8)
        
        return PyxelUtils.get_tile_at(tile_x, tile_y)
    
    @staticmethod
    def sprite_above(sprite: Sprite, offset_x: float) -> Tuple[int, int]:
        head_x = offset_x + int(sprite.xcenter)
        head_y = sprite.top - 1
        
        tile_x = int(head_x // 8)
        tile_y = int(head_y // 8)
        
        return PyxelUtils.get_tile_at(tile_x, tile_y)
    
    @staticmethod
    def sprite_behind(sprite: Sprite, offset_x: float) -> Tuple[int, int]:
        back_x = offset_x + int(sprite.xcenter)
        back_y = int(sprite.ycenter)
        
        tile_x = int(back_x // 8)
        tile_y = int(back_y // 8)
        
        return PyxelUtils.get_tile_at(tile_x, tile_y)
    
    @staticmethod
    def block_right(sprite: Sprite, offset_x: float) -> bool:
        right_x = offset_x + sprite.right + 1
        y_positions = [sprite.top+2, sprite.ycenter, sprite.bottom-2]
        
        tile_x = int(right_x // 8)
        
        for pos_y in y_positions:
            tile_y = int(pos_y // 8)
            tile = PyxelUtils.get_tile_at(tile_x, tile_y)
            
            if PyxelUtils.what_world_item(tile) == WorldItems.GROUND:
                return True
        
        return False
    
    @staticmethod
    def block_left(sprite: Sprite, offset_x: float) -> bool:
        left_x = offset_x + sprite.left - 1
        y_positions = [sprite.top+2, sprite.ycenter, sprite.bottom-2]
        
        tile_x = int(left_x // 8)
        
        for pos_y in y_positions:
            tile_y = int(pos_y // 8)
            tile = PyxelUtils.get_tile_at(tile_x, tile_y)
            
            if PyxelUtils.what_world_item(tile) == WorldItems.GROUND:
                return True
        
        return False