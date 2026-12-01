import math
from typing import Any

from .furniture_catalog import FurnitureCatalog
from ..primitives.coord import Coord
from .furniture_blueprints import FurnitureBlueprint
from ..primitives.html_element import HtmlElement
from ..primitives.height_difference import HeightDifference
from ..primitives.part import NestledPart, Part
from ..primitives.style import Style


class NestledChild:
    index: int
    child: "Furniture"
    parent_blueprint: FurnitureBlueprint

    def get_div_index(self):
        """Return the index of the div of the parent furniture where this child should be placed inside."""
        return self.parent_blueprint.nestled_levels[self.index]

    def to_nestled_part(self, is_edit_mode: bool):
        return NestledPart(self.get_div_index(), self.child.part(is_edit_mode))

    def __init__(self, index: int, child: "Furniture", parent_blueprint: FurnitureBlueprint):
        self.index = index
        self.child = child
        self.parent_blueprint = parent_blueprint

    @staticmethod
    def from_json(json: list, parent_rotation: float, parent_blueprint: FurnitureBlueprint):
        index = int(json[0])
        child = Furniture.from_json(json[1], parent_rotation)
        return NestledChild(index, child, parent_blueprint)


class Furniture:
    blueprint: FurnitureBlueprint
    position: Coord
    rotation: float
    children: list[NestledChild]
    id: str

    def translate(self, translation: Coord):
        self.position += translation

    @property
    def height_difference(self):
        return HeightDifference(
            self.position,
            self.blueprint.height_difference_size,
            math.radians(self.rotation)
        )

    def part(self, is_edit_mode: bool):
        return Part(
            self.position,
            self.blueprint.size,
            self.blueprint.css_classes,
            styles = [Style('--rotation', self.rotation)],
            divs = self.blueprint.divs,
            child_parts = [furniture.to_nestled_part(is_edit_mode) for furniture in self.children],
            tag = 'div',
            child_divs_constructor = lambda: (HtmlElement('div', [HtmlElement('a', attributes={'href':f'./remove.php?id={self.id}'})]) if is_edit_mode else HtmlElement('div')),
        )

    @property
    def has_collision(self):
        return self.blueprint.has_collision
    
    def __init__(self, blueprint: FurnitureBlueprint, position: Coord, rotation: float, children: list[NestledChild], id: str):
        self.blueprint = blueprint
        self.position = position
        self.rotation = rotation
        self.children = children
        self.id = id

    @staticmethod
    def from_json(json: dict[str, Any], parent_rotation: float = 0) -> "Furniture":
        blueprint = FurnitureCatalog.get_blueprint(json['furniture_type'])
        position = Coord.from_json(json['position'])
        rotation = float(json['rotation']) + parent_rotation
        id = json["id"]

        if "children" in json:
            children = [NestledChild.from_json(child, rotation, blueprint) for child in json["children"]]
        else:
            children = []

        return Furniture(blueprint, position, rotation, children, id)
