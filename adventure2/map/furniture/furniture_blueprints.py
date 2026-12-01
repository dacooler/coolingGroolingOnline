from typing import Any

from ..primitives.size import Size


class FurnitureBlueprint:
    size: Size
    has_collision: bool
    height_difference_size: Size
    css_classes: list[str]
    divs: int
    nestled_levels: list[int]

    def __init__(self, size: Size, has_collision: bool, height_difference_depth: int, css_classes: list[str], divs: int = 5, nestled_levels: list[int] = []):
        self.size = size
        self.has_collision = has_collision
        self.height_difference_size = self.size.clone()
        self.height_difference_size.depth = height_difference_depth
        self.css_classes = css_classes
        self.divs = divs
        self.nestled_levels = nestled_levels if nestled_levels else []

        self._validate_nestled_levels()

    def _validate_nestled_levels(self):
        for nestled_level in self.nestled_levels:
            assert 0 <= nestled_level < self.divs, f"Nestled level '{nestled_level}' was outside the furniture divs '0 to {self.divs - 1}'; edit the furniture.json file to fix this."
    
    @staticmethod
    def from_json(json: dict[str, Any]):
        size = Size.from_json(json['size'])
        has_collision = json['has_collision']

        if not has_collision:
            height_difference = json['height_difference']
        else:
            height_difference = 0
        css_classes = json['css_classes']

        try:
            divs = json['divs']
        except KeyError:
            divs = 5

        try:
            nestled_levels = json['nestled_levels']
        except KeyError:
            nestled_levels = []

        return FurnitureBlueprint(size, has_collision, height_difference, css_classes + ["furniture"], divs, nestled_levels)
 
