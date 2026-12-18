import colorsys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

from gui_agent.schemas.models import Observation

PANEL_WIDTH = 380
ROW_HEIGHT = 15
LIGHT, GREY, DIM = (230, 230, 230), (150, 150, 150), (110, 110, 110)


def annotate(observation: Observation, output_path: Path) -> Path:
    """Draw each element on the screenshot, colored and numbered by id, with a list of all of them on the right."""
    screenshot = Image.open(observation.screenshot_path).convert("RGBA")
    fills = Image.new("RGBA", screenshot.size)
    marks = Image.new("RGBA", screenshot.size)
    draw_fill, draw_mark = ImageDraw.Draw(fills), ImageDraw.Draw(marks)
    label_font = ImageFont.truetype("segoeuib.ttf", 11)
    labels = []

    # Element rects are in screen pixels; the screenshot starts at the window's corner.
    left, top = observation.window.rect.left, observation.window.rect.top
    for element in observation.elements:
        color = element_color(element.id)
        r = element.rect
        box = (r.left - left, r.top - top, r.right - left - 1, r.bottom - top - 1)
        draw_fill.rectangle(box, fill=(*color, 40))
        draw_mark.rectangle(box, outline=color, width=2)

        text = str(element.id)
        width = int(draw_mark.textlength(text, font=label_font)) + 6
        label = free_spot(box[0], box[1], width, 13, labels, screenshot.width)
        labels.append(label)
        draw_mark.rectangle(label, fill=color)
        draw_mark.text((label[0] + 3, label[1] - 1), text, font=label_font, fill="black")

    height = max(screenshot.height, (len(observation.elements) + 2) * ROW_HEIGHT)
    canvas = Image.new("RGB", (screenshot.width + PANEL_WIDTH, height), (24, 24, 24))
    canvas.paste(Image.alpha_composite(Image.alpha_composite(screenshot, fills), marks), (0, 0))

    draw = ImageDraw.Draw(canvas)
    list_font = ImageFont.truetype("segoeui.ttf", 12)
    x = screenshot.width + 10
    draw.text((x, 4), f"{observation.window.title}: {len(observation.elements)} elements", font=list_font, fill=LIGHT)
    for row, element in enumerate(observation.elements, start=1):
        y = 6 + row * ROW_HEIGHT
        name = " ".join(element.name.split())  # names can hold line breaks
        if len(name) > 30:
            name = name[:29] + "…"
        draw.rectangle((x, y + 2, x + 10, y + 12), fill=element_color(element.id))
        draw.text((x + 16, y), str(element.id), font=list_font, fill=LIGHT)
        draw.text((x + 42, y), element.control_type, font=list_font, fill=GREY)
        draw.text((x + 124, y), name or "(no name)", font=list_font, fill=LIGHT if name else DIM)

    canvas.save(output_path)
    return output_path


def element_color(element_id: int) -> tuple[int, int, int]:
    # Golden-ratio hue steps keep neighbouring ids far apart in color.
    r, g, b = colorsys.hsv_to_rgb((element_id * 0.618034) % 1, 0.85, 0.95)
    return int(r * 255), int(g * 255), int(b * 255)


def free_spot(x: int, y: int, width: int, height: int, taken: list, max_x: int) -> tuple[int, int, int, int]:
    """First spot at or right of (x, y) that covers no label in taken; moves down a row at max_x."""
    start_x = x
    while any(x < r and l < x + width and y < b and t < y + height for l, t, r, b in taken):
        x += width + 1
        if x + width > max_x:
            x, y = start_x, y + height + 1
    return x, y, x + width, y + height
