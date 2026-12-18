from pathlib import Path
import webbrowser

diary = Path(__file__).with_name("birthday_diary_12_pages_fixed_opening.html").resolve()
webbrowser.open(diary.as_uri())
