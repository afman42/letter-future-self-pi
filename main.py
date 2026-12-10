import os


ENTRY_TEXT = "Dear future me, remember the night you refreshed a dead chart at 3 a.m., waiting for a coin you had bought on a stranger's certainty to forgive you. It did not. The loss was not the money; it was renting your sleep to hope. Now you write the reason before you buy, and the exit before you enter. If you cannot explain it to tired, future you, do not make him pay for it. — Past you, still learning"


def write_entry():
    assert 1 <= len(ENTRY_TEXT) <= 500
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY_TEXT)


if __name__ == "__main__":
    write_entry()
