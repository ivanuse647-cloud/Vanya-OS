from pathlib import Path

from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.util import Inches, Pt


OUT = Path(__file__).with_name("VANYA-OS-demo.pptx")
W, H = 13.333, 7.5
BG = "101827"
PANEL = "192538"
PANEL_LIGHT = "22334A"
ACCENT = "52D6BE"
BLUE = "79A4FF"
TEXT = "F4F7FF"
MUTED = "A8B6C8"
FONT = "Aptos"


def color(value):
    return RGBColor.from_string(value)


def rect(slide, x, y, w, h, fill, rounded=True, line=None, name=None):
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE,
        Inches(x), Inches(y), Inches(w), Inches(h),
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color(fill)
    shape.line.fill.background() if line is None else None
    if line:
        shape.line.color.rgb = color(line)
    if name:
        shape.name = name
    return shape


def text(slide, value, x, y, w, h, size=16, fg=TEXT, bold=False,
         align=PP_ALIGN.LEFT, valign=MSO_ANCHOR.MIDDLE, name=None):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        box.name = name
    frame = box.text_frame
    frame.clear()
    frame.word_wrap = True
    frame.margin_left = Inches(0.06)
    frame.margin_right = Inches(0.06)
    frame.margin_top = Inches(0.02)
    frame.margin_bottom = Inches(0.02)
    frame.vertical_anchor = valign
    p = frame.paragraphs[0]
    p.alignment = align
    run = p.add_run()
    run.text = value
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = bold
    run.font.color.rgb = color(fg)
    return box


def button(slide, label, x, y, w, h, target, fill=PANEL_LIGHT,
           fg=TEXT, size=13):
    shape = rect(slide, x, y, w, h, fill)
    shape.click_action.target_slide = target
    tf = shape.text_frame
    tf.clear()
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.07)
    tf.margin_right = Inches(0.07)
    p = tf.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    run = p.add_run()
    run.text = label
    run.font.name = FONT
    run.font.size = Pt(size)
    run.font.bold = True
    run.font.color.rgb = color(fg)
    return shape


def new_slide(prs, name, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.name = name
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = color(BG)
    rect(slide, 0, 0, W, 0.54, PANEL, rounded=False)
    text(slide, "✦  VANYA OS", 0.38, 0.05, 2.3, 0.42, 18, ACCENT, True)
    text(slide, subtitle, 2.55, 0.05, 5.6, 0.42, 11, MUTED)
    text(slide, "Vanya  •  09:41", 10.55, 0.05, 2.35, 0.42, 11, TEXT, True,
         PP_ALIGN.RIGHT, name="Clock" if name == "Рабочий стол" else None)
    rect(slide, 0, 6.78, W, 0.72, "0B1220", rounded=False)
    return slide


def add_dock(slide, pages, current):
    items = [
        ("⌂", "Рабочий стол", "home"),
        ("▦", "Пуск", "start"),
        ("📁", "Файлы", "explorer"),
        ("✎", "Заметки", "notes"),
        (">_", "Терминал", "terminal"),
    ]
    widths = [1.65, 1.35, 1.55, 1.55, 1.65]
    total = sum(widths) + 0.12 * (len(widths) - 1)
    x = (W - total) / 2
    for (icon, label, key), width in zip(items, widths):
        fill = "263B4B" if key == current else "172334"
        color_text = ACCENT if key == current else TEXT
        button(slide, f"{icon}  {label}", x, 6.88, width, 0.48,
               pages[key], fill, color_text, 10)
        x += width + 0.12


def add_app_card(slide, x, y, icon, title, caption, target):
    card = rect(slide, x, y, 2.05, 1.55, PANEL)
    card.click_action.target_slide = target
    text(slide, icon, x + 0.12, y + 0.12, 1.8, 0.54, 25, ACCENT, True,
         PP_ALIGN.CENTER)
    text(slide, title, x + 0.1, y + 0.68, 1.85, 0.34, 13, TEXT, True,
         PP_ALIGN.CENTER)
    text(slide, caption, x + 0.1, y + 1.08, 1.85, 0.28, 9, MUTED,
         align=PP_ALIGN.CENTER)


def build():
    prs = Presentation()
    prs.slide_width = Inches(W)
    prs.slide_height = Inches(H)

    pages = {}
    pages["home"] = new_slide(prs, "Рабочий стол", "Твой рабочий стол")
    pages["start"] = new_slide(prs, "Меню Пуск", "Приложения и разделы")
    pages["explorer"] = new_slide(prs, "Проводник", "Файлы")
    pages["notes"] = new_slide(prs, "Заметки", "Блокнот")
    pages["terminal"] = new_slide(prs, "Терминал", "Командная строка — демонстрация")
    pages["calculator"] = new_slide(prs, "Калькулятор", "Калькулятор — демонстрация")
    pages["settings"] = new_slide(prs, "Настройки", "Персонализация")

    # Desktop
    home = pages["home"]
    rect(home, 0.72, 1.02, 0.08, 0.96, ACCENT, rounded=False, name="VanyaAccent")
    text(home, "Привет, Ваня!", 0.72, 0.98, 6.3, 0.65, 30, TEXT, True)
    text(home, "Добро пожаловать в свой цифровой мир.", 0.76, 1.63,
         6.5, 0.4, 15, MUTED)
    rect(home, 0.7, 2.35, 11.95, 0.02, "2A3A4E", rounded=False)
    text(home, "БЫСТРЫЙ ЗАПУСК", 0.78, 2.58, 3.2, 0.34, 11, ACCENT, True)
    cards = [
        (0.78, "📁", "Проводник", "Открыть файлы", "explorer"),
        (3.12, "📝", "Заметки", "Идеи под рукой", "notes"),
        (5.46, ">_", "Терминал", "Команды-примеры", "terminal"),
        (7.80, "⌗", "Калькулятор", "Быстрые расчёты", "calculator"),
        (10.14, "⚙", "Настройки", "Вид системы", "settings"),
    ]
    for x, icon, title, caption, key in cards:
        add_app_card(home, x, 3.08, icon, title, caption, pages[key])
    text(home, "Это интерактивная презентация: нажимай карточки и кнопки внизу.",
         0.78, 5.45, 10.8, 0.42, 12, MUTED)
    add_dock(home, pages, "home")

    # Start menu
    start = pages["start"]
    text(start, "Меню Пуск", 0.75, 0.92, 6.3, 0.55, 28, TEXT, True)
    text(start, "Выбери приложение", 0.78, 1.5, 4.5, 0.34, 13, MUTED)
    options = [
        ("📁  Проводник", "explorer"),
        ("📝  Заметки", "notes"),
        (">_  Терминал", "terminal"),
        ("⌗  Калькулятор", "calculator"),
        ("⚙  Настройки", "settings"),
        ("⌂  Рабочий стол", "home"),
    ]
    for i, (label, key) in enumerate(options):
        x = 0.8 + (i % 2) * 4.1
        y = 2.15 + (i // 2) * 1.05
        button(start, label, x, y, 3.7, 0.72, pages[key])
    text(start, "Нажми на пункт, чтобы открыть его экран.", 0.82, 5.8,
         7.5, 0.34, 11, MUTED)
    add_dock(start, pages, "start")

    # Explorer window
    explorer = pages["explorer"]
    rect(explorer, 0.7, 0.92, 11.95, 5.55, "E8EEF6")
    rect(explorer, 0.7, 0.92, 11.95, 0.52, "D7E1ED", rounded=False)
    text(explorer, "←     →       ⟳", 0.95, 0.96, 1.75, 0.4, 15, "273449", True)
    rect(explorer, 2.9, 1.02, 7.25, 0.32, "F8FAFC")
    text(explorer, "Этот компьютер", 3.05, 1.01, 4.6, 0.32, 11, "273449")
    text(explorer, "БЫСТРЫЙ ДОСТУП", 1.05, 1.72, 2.4, 0.3, 10, "64748B", True)
    for i, (icon, folder, count) in enumerate([
        ("📁", "Документы", "4 файла"),
        ("📁", "Загрузки", "2 файла"),
        ("📁", "Проекты", "3 файла"),
    ]):
        y = 2.2 + i * 0.95
        rect(explorer, 1.0, y, 10.95, 0.7, "F8FAFC")
        text(explorer, icon, 1.22, y + 0.05, 0.48, 0.55, 20, "334155")
        text(explorer, folder, 1.9, y + 0.06, 3.8, 0.54, 13, "1E293B", True)
        text(explorer, count, 8.6, y + 0.06, 2.7, 0.54, 11, "64748B",
             align=PP_ALIGN.RIGHT)
    text(explorer, "Демо-интерфейс: файлы здесь нарисованы для примера.",
         1.0, 5.4, 8.9, 0.38, 10, "64748B")
    add_dock(explorer, pages, "explorer")

    # Notes
    notes = pages["notes"]
    rect(notes, 0.72, 0.95, 11.9, 5.5, "F7F1DC")
    text(notes, "Мои заметки", 1.08, 1.22, 6.0, 0.55, 27, "273449", True)
    text(notes, "ИДЕИ НА БУДУЩЕЕ", 1.12, 2.12, 3.4, 0.3, 10, "728095", True)
    for i, line in enumerate([
        "•  Сделать свою игру",
        "•  Добавить новые темы",
        "•  Придумать полезное приложение",
    ]):
        text(notes, line, 1.15, 2.6 + i * 0.57, 8.8, 0.4, 16, "263449")
    text(notes, "В настоящей презентации текст заметок не сохраняется.",
         1.12, 5.55, 9.0, 0.35, 10, "728095")
    add_dock(notes, pages, "notes")

    # Terminal
    terminal = pages["terminal"]
    rect(terminal, 0.75, 1.0, 11.8, 5.35, "09111C")
    rect(terminal, 0.75, 1.0, 11.8, 0.5, "1D2938", rounded=False)
    text(terminal, "●  ●  ●       VANYA TERMINAL", 1.0, 1.03, 5.5, 0.38,
         12, ACCENT, True)
    text(terminal, "vanya@desktop:~$ help", 1.15, 1.95, 8.0, 0.42,
         15, ACCENT, True)
    text(terminal, "Команды демо-терминала:", 1.15, 2.55, 5.0, 0.38,
         13, TEXT, True)
    for i, command in enumerate(("help", "about", "date", "clear")):
        text(terminal, f"$ {command}", 1.25, 3.05 + i * 0.48, 3.7, 0.35,
             12, "A8C7FA")
    text(terminal, "Безопасная имитация: команды не запускаются на Mac.",
         1.15, 5.55, 9.6, 0.35, 10, MUTED)
    add_dock(terminal, pages, "terminal")

    # Calculator demo
    calc = pages["calculator"]
    rect(calc, 4.0, 1.05, 5.35, 5.2, PANEL)
    text(calc, "КАЛЬКУЛЯТОР", 4.35, 1.36, 4.65, 0.42, 14, MUTED, True,
         PP_ALIGN.RIGHT)
    text(calc, "2 + 2", 4.35, 2.0, 4.65, 0.55, 25, TEXT, False,
         PP_ALIGN.RIGHT)
    text(calc, "4", 4.35, 2.62, 4.65, 0.72, 34, ACCENT, True,
         PP_ALIGN.RIGHT)
    text(calc, "Демо-макет: вычисления в презентации не выполняются.",
         4.35, 4.15, 4.65, 0.4, 10, MUTED, align=PP_ALIGN.CENTER)
    button(calc, "⌂  На рабочий стол", 4.35, 4.72, 4.65, 0.62,
           pages["home"], "22334A", TEXT, 11)
    add_dock(calc, pages, "home")

    # Settings
    settings = pages["settings"]
    text(settings, "Настройки VANYA OS", 0.8, 1.0, 7.0, 0.62, 28, TEXT, True)
    for i, (label, value) in enumerate([
        ("Тема", "Vanya Dark"),
        ("Акцентный цвет", "Бирюзовый"),
        ("Звук интерфейса", "Включён"),
        ("Обои", "Космос"),
    ]):
        y = 1.95 + i * 0.88
        rect(settings, 0.82, y, 8.7, 0.66, PANEL)
        text(settings, label, 1.1, y + 0.05, 4.4, 0.55, 13, TEXT, True)
        text(settings, value, 5.7, y + 0.05, 3.2, 0.55, 12, ACCENT,
             align=PP_ALIGN.RIGHT)
    text(settings, "Настройки показаны для демонстрации интерфейса.",
         0.85, 5.72, 8.5, 0.35, 10, MUTED)
    add_dock(settings, pages, "settings")

    prs.core_properties.title = "VANYA OS — PowerPoint Demo"
    prs.core_properties.subject = "Clickable OS interface mockup for PowerPoint and WPS Office"
    prs.core_properties.author = "Vanya"
    prs.save(OUT)
    print(OUT)


if __name__ == "__main__":
    build()
