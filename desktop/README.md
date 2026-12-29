# Vanya OS Desktop

Vanya OS — Python/Tkinter desktop environment with internal windows, Explorer, Notes, Games, Terminal, Store, Task Manager, Control Center and many built-in tools.

## Новое

- 🖥️ Значки рабочего стола можно перетаскивать мышкой.
- 🪟 Значки собраны в контрастные карточки с подсветкой при наведении.
- 💾 Раскладка значков сохраняется в `desktop_icons.json`.
- 📌 Панель задач в стиле Windows 10.
- 📁 Проводник, 📝 Заметки и 🎮 Игры закреплены по центру панели задач.
- 🔎 Поиск на панели задач.
- 🧰 50 встроенных функций Vanya OS.

Требуется Python 3.10+ с Tkinter. Установка Pillow необязательна и улучшает масштабирование обоев.

## Запуск

### macOS / Linux

```bash
python3 vanya_desktop.py
```

### Windows

```bat
py -3 vanya_desktop.py
```

Из корня репозитория также можно запустить `python3 desktop/vanya_desktop.py`.

## Структура

- `vanya_desktop.py` — основной графический интерфейс
- `vanya_os.py` — консольные функции
- `vanya_classic.py` — классические функции и игры
- `desktop_icons.json` — пользовательская раскладка значков, создаётся при запуске
- `mods/` — моды Vanya OS
- `notes/` — заметки
- `vanya_apps/` — встроенные приложения

Папки с пользовательскими данными создаются при запуске и исключены из Git через `.gitignore`.

## Лицензия

MIT — см. `LICENSE`.
