# VANYA OS PowerPoint / WPS demo

`VANYA-OS-demo.pptx` is a clickable interface mockup made from slides. Start the slide show and use the cards or bottom dock to move between the desktop, Start menu, Explorer, Notes, Terminal, Calculator, and Settings.

This is a presentation, not an operating system. Explorer, Notes, Calculator, and Terminal are visual demos: they do not access files, save text, calculate values, or run computer commands. The links work without macros in PowerPoint and WPS Office.

## Optional VBA scripts

`VanyaOSButtons.bas` contains safe optional PowerPoint macros for slide navigation, updating the demo clock, and changing the accent shape. It does not execute terminal commands.

1. Open the presentation in desktop PowerPoint.
2. To use macros, save a copy as **PowerPoint Macro-Enabled Presentation (`.pptm`)**.
3. Open the VBA editor, import `VanyaOSButtons.bas`, and allow macros only if you trust the source.
4. Assign a macro to a shape using **Insert → Action → Run macro** (or the equivalent in your PowerPoint/WPS version).

Macro import/assignment support varies by app and version, especially in WPS Office for macOS. The built-in slide links are the recommended way to use the demo.

## Rebuild

The deck was generated with Python and `python-pptx`. To rebuild:

```sh
python3 -m pip install python-pptx
python3 build_deck.py
```
