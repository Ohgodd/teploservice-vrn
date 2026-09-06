#!/usr/bin/env python3
"""
Проходит по всем .html файлам в указанной папке (рекурсивно),
находит в них JSON-LD блоки <script type="application/ld+json">...</script>,
и добавляет/обновляет поле "address" в объекте с "@type": "Organization".

Использование:
    python3 fix_schema.py /путь/к/репозиторию
"""

import json
import re
import sys
from pathlib import Path

ADDRESS = {
    "@type": "PostalAddress",
    "addressLocality": "Воронеж",
    "addressRegion": "Воронежская область",
    "streetAddress": "ул. Солнечная, д. 12в, офис 36",
}

SCRIPT_RE = re.compile(
    r'(<script[^>]*type=["\']application/ld\+json["\'][^>]*>)(.*?)(</script>)',
    re.DOTALL | re.IGNORECASE,
)


def add_address_to_organization(data: dict) -> bool:
    """Ищет объект Organization в @graph и добавляет address. Возвращает True, если что-то поменяли."""
    changed = False
    graph = data.get("@graph")
    if not isinstance(graph, list):
        return False

    for item in graph:
        if not isinstance(item, dict):
            continue
        item_type = item.get("@type")
        is_org = item_type == "Organization" or (
            isinstance(item_type, list) and "Organization" in item_type
        )
        if is_org:
            if item.get("address") != ADDRESS:
                item["address"] = ADDRESS
                changed = True

    return changed


def dumps_php_style(data: dict) -> str:
    """Сериализует JSON так же, как это делает стандартный PHP json_encode():
    без пробелов, с экранированием слэшей и не-ASCII символов."""
    text = json.dumps(data, ensure_ascii=True, separators=(",", ":"))
    text = text.replace("/", "\\/")
    return text


def process_file(path: Path) -> bool:
    original = path.read_text(encoding="utf-8")
    file_changed = False

    def replace(match: re.Match) -> str:
        nonlocal file_changed
        open_tag, json_text, close_tag = match.group(1), match.group(2), match.group(3)
        try:
            data = json.loads(json_text)
        except json.JSONDecodeError:
            return match.group(0)  # не трогаем, если это не валидный JSON

        if "@graph" not in data:
            return match.group(0)

        changed = add_address_to_organization(data)
        if not changed:
            return match.group(0)

        file_changed = True
        new_json_text = dumps_php_style(data)
        return f"{open_tag}{new_json_text}{close_tag}"

    updated = SCRIPT_RE.sub(replace, original)

    if file_changed:
        path.write_text(updated, encoding="utf-8")

    return file_changed


def main():
    if len(sys.argv) != 2:
        print("Использование: python3 fix_schema.py /путь/к/репозиторию")
        sys.exit(1)

    root = Path(sys.argv[1])
    if not root.is_dir():
        print(f"Папка не найдена: {root}")
        sys.exit(1)

    html_files = list(root.rglob("*.html"))
    print(f"Найдено {len(html_files)} html-файлов")

    changed_count = 0
    for f in html_files:
        try:
            if process_file(f):
                changed_count += 1
                print(f"  обновлён: {f}")
        except Exception as e:
            print(f"  ОШИБКА в {f}: {e}")

    print(f"\nГотово. Изменено файлов: {changed_count} из {len(html_files)}")


if __name__ == "__main__":
    main()