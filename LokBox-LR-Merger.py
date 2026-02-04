from pathlib import Path
import re
import shutil

deviceId: str = input("Enter deviceId: ").strip()
data_folder = Path(__file__).resolve().parent / "data" / deviceId
data_folder.mkdir(parents=True, exist_ok=True)
print(f"Created folder: {data_folder}")

# Process both L and R source folders. For L: add 32. For R: new = 33 - old.
sides = {
    "L": lambda n: str((33 - int(n)) + (1 if int(n) % 2 == 0 else -1) + 32),
    "R": lambda n: str((33 - int(n)) + (1 if int(n) % 2 == 0 else -1)),
}

for side, transform in sides.items():
    source_base = data_folder.parent / f"{deviceId}{side}"

    for subdir in ("CV", "EIS"):
        src_dir = source_base / subdir
        dst_dir = data_folder / subdir
        dst_dir.mkdir(parents=True, exist_ok=True)

        if not src_dir.exists():
            print(f"Source directory does not exist, skipping: {src_dir}")
            continue

        for src_path in src_dir.iterdir():
            if not src_path.is_file():
                continue
            name = src_path.name
            m = re.search(r"\d+", name)
            if not m:
                print(f"Skipping (no number found): {src_path}")
                continue
            old_num = m.group()
            try:
                new_num = transform(old_num)
            except Exception as e:
                print(f"Failed to transform number {old_num} in {src_path}: {e}")
                continue
            new_name = name[: m.start()] + new_num + name[m.end() :]
            dest_path = dst_dir / new_name
            shutil.copy2(src_path, dest_path)
            print(f"Copied {side} {src_path.name} -> {dest_path.name}")