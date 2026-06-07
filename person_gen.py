from dataclasses import dataclass
from enum import Enum
import json
from os.path import abspath
from random import choice, randint

class VGender(Enum):
    MAN = 'man'
    WOMAN = 'woman'
    OTHER = 'other'

class VSphere(Enum):
    OUT_TOWN_AGRICULTURE = 'out of town, agriculture'
    IN_TOWN_PHYSICAL = 'in town, commerce/construction'
    IN_TOWN_INTERPERSONAL = 'in town, interpersonal'
    OUT_TOWN_OTHER = 'out of town, non-agricultural'


@dataclass
class Villager:
    name: str
    description: str
    gender: VGender
    sphere: VSphere

    def __str__(self):
        return f"{self.name}, a {self.description} ({self.gender}, {self.sphere}"


class VillagerGenerator:
    names: dict[str, list[str]]

    def __init__(self, names_pth=None):
        names_pth = names_pth or abspath('names.json')
        with open(names_pth) as f:
            self.names = json.load(f)

    def gen_villager(self) -> Villager:
        return self.to_villager(randint(0, 52))

    def to_villager(self, n) -> Villager:
        if n < 0 or n > 52:
            raise ValueError("invalid value")
        (suit, value) = divmod(n, 13)
        sphere = None
        description = None
        gender = VGender.OTHER
        match suit:
            case 0:
                sphere = VSphere.OUT_TOWN_AGRICULTURE
            case 1:
                sphere = VSphere.IN_TOWN_PHYSICAL
            case 2:
                sphere = VSphere.IN_TOWN_INTERPERSONAL
            case 3:
                sphere = VSphere.OUT_TOWN_OTHER
            case n:
                raise ValueError(f'invalid suit {n}')
        match value:
            case 0:
                description = 'young girl'
                gender = VGender.WOMAN
            case 1:
                description = 'young boy'
                gender = VGender.MAN
            case 2:
                description = 'teen girl'
                gender = VGender.WOMAN
            case 3:
                description = 'teen boy'
                gender = VGender.MAN
            case 4:
                description = 'early-20s woman'
                gender = VGender.WOMAN
            case 5:
                description = 'early-20s man'
                gender = VGender.MAN
            case 6:
                description = 'late-20s woman'
                gender = VGender.WOMAN
            case 7:
                description = 'late-20s man'
                gender = VGender.MAN
            case 8:
                description = 'woman in her 30s'
                gender = VGender.WOMAN
            case 9:
                description = 'man in his 30s'
                gender = VGender.MAN
            case 10:
                description = 'woman in her 40s+'
                gender = VGender.WOMAN
            case 11:
                description = 'man in his 40s+'
                gender = VGender.MAN
            case 12:
                description = '~other~'
        name = self.gen_name(gender)
        if description is None:
            raise ValueError("description shouldn't be None")
        if sphere is None:
            raise ValueError("sphere shouldn't be None")
        if name is None:
            raise ValueError("name shouldn't be None")
        return Villager(name, description, gender, sphere)

    def gen_name(self, gender: VGender) -> str:
        match gender:
            case VGender.OTHER:
                if randint(0, 1) == 0:
                    return self.gen_name(VGender.MAN)
                else:
                    return self.gen_name(VGender.WOMAN)
            case VGender.MAN:
                first = choice(self.names['men'])
                last = choice(self.names['last'])
                return f'{first} {last}'
            case VGender.WOMAN:
                first = choice(self.names['women'])
                last = choice(self.names['last'])
                return f'{first} {last}'




# def make_villager():
#     [o,d] = to_villager(randint(0, 52))
#     print(f'an {o} {d}')
