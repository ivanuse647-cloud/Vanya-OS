import hashlib
import json
import zipfile
from pathlib import Path


ROOT = Path(__file__).parent
OUTPUT = ROOT / "VANYA-OS-20x20.sb3"
LIST_ID = "pixel-grid"
LIST_NAME = "Пиксели 20x20"
VARIABLES = {
    "i": "i",
    "row": "строка",
    "col": "столбец",
    "sx": "x клетки",
    "sy": "y клетки",
    "allowed": "можно нажать",
}


class Blocks:
    def __init__(self):
        self.data = {}
        self.counter = 0

    def add(self, opcode, fields=None, inputs=None, top=False):
        self.counter += 1
        block_id = f"b{self.counter}"
        self.data[block_id] = {
            "opcode": opcode,
            "next": None,
            "parent": None,
            "inputs": inputs or {},
            "fields": fields or {},
            "shadow": False,
            "topLevel": top,
            **({"x": 40, "y": self.counter * 35} if top else {}),
        }
        for value in self.data[block_id]["inputs"].values():
            if len(value) == 2 and isinstance(value[1], str):
                self.data[value[1]]["parent"] = block_id
        return block_id

    def chain(self, *block_ids):
        for first, second in zip(block_ids, block_ids[1:]):
            self.data[first]["next"] = second
            self.data[second]["parent"] = first
        return block_ids[0]

    def substack(self, owner, name, first):
        self.data[owner]["inputs"][name] = [2, first]
        self.data[first]["parent"] = owner

    @staticmethod
    def number(value):
        return [1, [4, str(value)]]

    @staticmethod
    def color(value):
        return [1, [9, value]]

    def var(self, name):
        return self.add(
            "data_variable",
            fields={"VARIABLE": [VARIABLES[name], name]},
        )

    def math2(self, opcode, first, second):
        return self.add(
            opcode,
            inputs={"NUM1": first, "NUM2": second},
        )

    def compare(self, opcode, first, second):
        return self.add(
            opcode,
            inputs={"OPERAND1": first, "OPERAND2": second},
        )

    def list_item(self, index):
        return self.add(
            "data_itemoflist",
            fields={"LIST": [LIST_NAME, LIST_ID]},
            inputs={"INDEX": index},
        )

    def set_var(self, name, value):
        return self.add(
            "data_setvariableto",
            fields={"VARIABLE": [VARIABLES[name], name]},
            inputs={"VALUE": value},
        )

    def change_var(self, name, value):
        return self.add(
            "data_changevariableby",
            fields={"VARIABLE": [VARIABLES[name], name]},
            inputs={"VALUE": value},
        )

    def pen_color(self, hex_color):
        return self.add(
            "pen_setPenColorToColor",
            inputs={"COLOR": self.color(hex_color)},
        )


def build_backdrop():
    grid = []
    for cell in range(21):
        x = 80 + cell * 16
        y = 20 + cell * 16
        grid.append(f'<path d="M{x} 20V340" stroke="#304156"/>')
        grid.append(f'<path d="M80 {y}H400" stroke="#304156"/>')
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="480" height="360" '
        'viewBox="0 0 480 360">'
        '<rect width="480" height="360" fill="#101827"/>'
        '<text x="240" y="15" text-anchor="middle" fill="#52d6be" '
        'font-family="Arial" font-size="11" font-weight="bold">'
        'VANYA OS  •  PIXEL SCREEN 20 × 20</text>'
        '<rect x="79" y="19" width="322" height="322" rx="3" '
        'fill="#18263a" stroke="#52d6be" stroke-width="2"/>'
        + "".join(grid)
        + '<text x="240" y="355" text-anchor="middle" fill="#a8b6c8" '
        'font-family="Arial" font-size="9">КЛИК — ВКЛЮЧИТЬ / ВЫКЛЮЧИТЬ ПИКСЕЛЬ</text>'
        '</svg>'
    ).encode()


def build_pixel_costume():
    return (
        '<svg xmlns="http://www.w3.org/2000/svg" width="14" height="14" '
        'viewBox="0 0 14 14"><rect width="14" height="14" fill="#ffffff"/>'
        '</svg>'
    ).encode()


def make_project_blocks():
    b = Blocks()

    # Startup: initialize 400 off pixels, draw the empty screen, then listen.
    green_flag = b.add("event_whenflagclicked", top=True)
    clear_list = b.add(
        "data_deletealloflist",
        fields={"LIST": [LIST_NAME, LIST_ID]},
    )
    fill_list = b.add(
        "control_repeat",
        inputs={"TIMES": b.number(400), "SUBSTACK": [2, None]},
    )
    add_zero = b.add(
        "data_addtolist",
        fields={"LIST": [LIST_NAME, LIST_ID]},
        inputs={"ITEM": b.number(0)},
    )
    b.substack(fill_list, "SUBSTACK", add_zero)
    set_allowed = b.set_var("allowed", b.number(1))
    broadcast_initial = b.add(
        "event_broadcast",
        fields={"BROADCAST_OPTION": ["перерисовать экран", "redraw"]},
    )
    forever = b.add("control_forever", inputs={"SUBSTACK": [2, None]})
    b.chain(green_flag, clear_list, fill_list, set_allowed, broadcast_initial, forever)

    # Mouse handling: calculate row/column and list index, toggle 0/1.
    left = b.compare("operator_gt", [2, b.add("sensing_mousex")], b.number(-160))
    right = b.compare("operator_lt", [2, b.add("sensing_mousex")], b.number(160))
    above = b.compare("operator_gt", [2, b.add("sensing_mousey")], b.number(-160))
    below = b.compare("operator_lt", [2, b.add("sensing_mousey")], b.number(160))
    inside_x = b.add("operator_and", inputs={"OPERAND1": [2, left], "OPERAND2": [2, right]})
    inside_y = b.add("operator_and", inputs={"OPERAND1": [2, above], "OPERAND2": [2, below]})
    inside = b.add("operator_and", inputs={"OPERAND1": [2, inside_x], "OPERAND2": [2, inside_y]})
    down = b.add("sensing_mousedown")
    clicked = b.add("operator_and", inputs={"OPERAND1": [2, down], "OPERAND2": [2, inside]})
    mouse_if = b.add("control_if", inputs={"CONDITION": [2, clicked], "SUBSTACK": [2, None]})
    b.substack(forever, "SUBSTACK", mouse_if)

    allowed_check = b.add(
        "control_if",
        inputs={"CONDITION": [2, b.var("allowed")], "SUBSTACK": [2, None]},
    )
    b.substack(mouse_if, "SUBSTACK", allowed_check)
    lock = b.set_var("allowed", b.number(0))

    mouse_x_plus = b.math2("operator_add", [2, b.add("sensing_mousex")], b.number(160))
    col_div = b.math2("operator_divide", [2, mouse_x_plus], b.number(16))
    col_floor = b.add(
        "operator_mathop",
        fields={"OPERATOR": ["floor", None]},
        inputs={"NUM": [2, col_div]},
    )
    set_col = b.set_var("col", [2, col_floor])

    mouse_y_diff = b.math2("operator_subtract", b.number(160), [2, b.add("sensing_mousey")])
    row_div = b.math2("operator_divide", [2, mouse_y_diff], b.number(16))
    row_floor = b.add(
        "operator_mathop",
        fields={"OPERATOR": ["floor", None]},
        inputs={"NUM": [2, row_div]},
    )
    set_row = b.set_var("row", [2, row_floor])

    row_times_20 = b.math2("operator_multiply", [2, b.var("row")], b.number(20))
    col_plus_one = b.math2("operator_add", [2, b.var("col")], b.number(1))
    cell_index = b.math2("operator_add", [2, row_times_20], [2, col_plus_one])
    set_index = b.set_var("i", [2, cell_index])

    old_value = b.list_item([2, b.var("i")])
    is_on = b.compare("operator_equals", [2, old_value], b.number(1))
    toggle = b.add(
        "control_if_else",
        inputs={
            "CONDITION": [2, is_on],
            "SUBSTACK": [2, None],
            "SUBSTACK2": [2, None],
        },
    )
    b.substack(allowed_check, "SUBSTACK", lock)
    b.chain(lock, set_col, set_row, set_index, toggle)

    turn_off = b.add(
        "data_replaceitemoflist",
        fields={"LIST": [LIST_NAME, LIST_ID]},
        inputs={"INDEX": [2, b.var("i")], "ITEM": b.number(0)},
    )
    turn_on = b.add(
        "data_replaceitemoflist",
        fields={"LIST": [LIST_NAME, LIST_ID]},
        inputs={"INDEX": [2, b.var("i")], "ITEM": b.number(1)},
    )
    b.substack(toggle, "SUBSTACK", turn_off)
    b.substack(toggle, "SUBSTACK2", turn_on)
    redraw = b.add(
        "event_broadcast",
        fields={"BROADCAST_OPTION": ["перерисовать экран", "redraw"]},
    )
    wait_release = b.add(
        "control_wait_until",
        inputs={
            "CONDITION": [2, b.add(
                "operator_not",
                inputs={"OPERAND": [2, b.add("sensing_mousedown")]},
            )]
        },
    )
    unlock = b.set_var("allowed", b.number(1))
    b.chain(toggle, redraw, wait_release, unlock)

    # Render one list item per cell using the Pen extension.
    received = b.add(
        "event_whenbroadcastreceived",
        fields={"BROADCAST_OPTION": ["перерисовать экран", "redraw"]},
        top=True,
    )
    clear_pen = b.add("pen_clear")
    start_i = b.set_var("i", b.number(1))
    render_loop = b.add(
        "control_repeat",
        inputs={"TIMES": b.number(400), "SUBSTACK": [2, None]},
    )
    b.chain(received, clear_pen, start_i, render_loop)

    i_minus_one_col = b.math2("operator_subtract", [2, b.var("i")], b.number(1))
    col_remainder = b.math2("operator_mod", [2, i_minus_one_col], b.number(20))
    set_render_col = b.set_var("col", [2, col_remainder])

    i_minus_one_row = b.math2("operator_subtract", [2, b.var("i")], b.number(1))
    row_quotient = b.math2("operator_divide", [2, i_minus_one_row], b.number(20))
    row_floor_render = b.add(
        "operator_mathop",
        fields={"OPERATOR": ["floor", None]},
        inputs={"NUM": [2, row_quotient]},
    )
    set_render_row = b.set_var("row", [2, row_floor_render])

    col_times_16 = b.math2("operator_multiply", [2, b.var("col")], b.number(16))
    x_value = b.math2("operator_add", b.number(-152), [2, col_times_16])
    set_x = b.set_var("sx", [2, x_value])

    row_times_16 = b.math2("operator_multiply", [2, b.var("row")], b.number(16))
    y_value = b.math2("operator_subtract", b.number(152), [2, row_times_16])
    set_y = b.set_var("sy", [2, y_value])

    goto = b.add(
        "motion_gotoxy",
        inputs={"X": [2, b.var("sx")], "Y": [2, b.var("sy")]},
    )
    pixel_value = b.list_item([2, b.var("i")])
    pixel_on = b.compare("operator_equals", [2, pixel_value], b.number(1))
    choose_color = b.add(
        "control_if_else",
        inputs={
            "CONDITION": [2, pixel_on],
            "SUBSTACK": [2, None],
            "SUBSTACK2": [2, None],
        },
    )
    b.substack(choose_color, "SUBSTACK", b.pen_color("#52D6BE"))
    b.substack(choose_color, "SUBSTACK2", b.pen_color("#142236"))
    show = b.add("looks_show")
    stamp = b.add("pen_stamp")
    hide = b.add("looks_hide")
    inc = b.change_var("i", b.number(1))
    b.substack(render_loop, "SUBSTACK", set_render_col)
    b.chain(
        set_render_col, set_render_row, set_x, set_y,
        goto, choose_color, show, stamp, hide, inc,
    )

    return b.data


def build():
    backdrop = build_backdrop()
    pixel = build_pixel_costume()
    backdrop_hash = hashlib.md5(backdrop).hexdigest()
    pixel_hash = hashlib.md5(pixel).hexdigest()

    stage = {
        "isStage": True,
        "name": "Stage",
        "variables": {},
        "lists": {LIST_ID: [LIST_NAME, []]},
        "broadcasts": {"redraw": "перерисовать экран"},
        "blocks": {},
        "comments": {},
        "currentCostume": 0,
        "costumes": [{
            "name": "VANYA 20x20",
            "assetId": backdrop_hash,
            "dataFormat": "svg",
            "md5ext": backdrop_hash + ".svg",
            "rotationCenterX": 240,
            "rotationCenterY": 180,
        }],
        "sounds": [],
        "volume": 100,
        "layerOrder": 0,
        "tempo": 60,
        "videoTransparency": 50,
        "videoState": "off",
        "textToSpeechLanguage": None,
    }

    sprite = {
        "isStage": False,
        "name": "Pixel painter",
        "variables": {
            var_id: [name, 0 if var_id != "allowed" else 1]
            for var_id, name in VARIABLES.items()
        },
        "lists": {},
        "broadcasts": {},
        "blocks": make_project_blocks(),
        "comments": {},
        "currentCostume": 0,
        "costumes": [{
            "name": "pixel",
            "assetId": pixel_hash,
            "dataFormat": "svg",
            "md5ext": pixel_hash + ".svg",
            "rotationCenterX": 7,
            "rotationCenterY": 7,
        }],
        "sounds": [],
        "volume": 100,
        "layerOrder": 1,
        "visible": False,
        "x": 0,
        "y": 0,
        "size": 100,
        "direction": 90,
        "draggable": False,
        "rotationStyle": "all around",
    }

    project = {
        "targets": [stage, sprite],
        "monitors": [{
            "id": LIST_ID,
            "mode": "list",
            "opcode": "data_listcontents",
            "params": {"LIST": LIST_NAME},
            "spriteName": None,
            "value": [],
            "width": 130,
            "height": 90,
            "x": 345,
            "y": 30,
            "visible": False,
        }],
        "extensions": ["pen"],
        "meta": {"semver": "3.0.0", "vm": "11.3.0", "agent": "VANYA OS Scratch demo"},
    }

    with zipfile.ZipFile(OUTPUT, "w", zipfile.ZIP_DEFLATED) as archive:
        archive.writestr("project.json", json.dumps(project, ensure_ascii=False))
        archive.writestr(backdrop_hash + ".svg", backdrop)
        archive.writestr(pixel_hash + ".svg", pixel)
    print(OUTPUT)


if __name__ == "__main__":
    build()
