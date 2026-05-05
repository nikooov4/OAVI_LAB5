from __future__ import annotations

import csv
import os
import shutil
from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MaxNLocator
from PIL import Image, ImageDraw, ImageFont


# =========================
# ВАРИАНТ 6
# =========================

VARIANT = 6
ALPHABET_NAME = "Персидский алфавит"

# Вариант 6 из задания:
# ا ب پ ت ث ج چ ح خ د ذ ر ز ژ س ش ص ض ط ظ ع غ ف ق ک گ ل م ن و ه ی
SYMBOLS = list("ابپتثجچحخدذرزژسشصضطظعغفقکگلمنوهی")


# =========================
# ПАРАМЕТРЫ
# =========================

FONT_SIZE = 96
CANVAS_SIZE = (220, 220)
BIN_THRESHOLD = 200
TRIM_PADDING = 2

BASE_DIR = Path(__file__).resolve().parent

RESULTS_DIR = BASE_DIR / "results"
SRC_DIR = BASE_DIR / "src"

TEMPLATES_DIR = SRC_DIR / "templates"
PROFILES_DIR = SRC_DIR / "profiles"

RESULTS_TEMPLATES_DIR = RESULTS_DIR / "templates"
RESULTS_PROFILES_DIR = RESULTS_DIR / "profiles"

CSV_PATH = RESULTS_DIR / "features.csv"
REPORT_PATH = BASE_DIR / "report.md"


@dataclass
class SymbolFeatures:
    index: int
    symbol: str
    unicode_code: str

    width: int
    height: int

    mass_total: int

    m_q1: int
    m_q2: int
    m_q3: int
    m_q4: int

    w_q1: float
    w_q2: float
    w_q3: float
    w_q4: float

    xc: float
    yc: float
    xc_norm: float
    yc_norm: float

    ix: float
    iy: float
    ix_norm: float
    iy_norm: float

    template_file: str
    profile_x_file: str
    profile_y_file: str


def ensure_clean_dir(path: Path) -> None:
    """
    Создает папку, если ее нет.
    Если папка уже существует, удаляет из нее файлы.
    """
    path.mkdir(parents=True, exist_ok=True)

    for child in path.iterdir():
        if child.is_file():
            child.unlink()
        elif child.is_dir():
            shutil.rmtree(child)


def setup_dirs() -> None:
    ensure_clean_dir(RESULTS_DIR)
    ensure_clean_dir(SRC_DIR)

    TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
    PROFILES_DIR.mkdir(parents=True, exist_ok=True)

    RESULTS_TEMPLATES_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_PROFILES_DIR.mkdir(parents=True, exist_ok=True)


def find_font_path() -> Path:
    """
    Ищет шрифт с поддержкой арабского/персидского письма.

    Можно вручную указать шрифт через переменную окружения:
    LAB5_FONT=/path/to/font.ttf
    """

    env_font = os.environ.get("LAB5_FONT")
    if env_font:
        env_path = Path(env_font)
        if env_path.exists():
            return env_path

    candidates = [
        # Положите шрифт рядом с .py файлом, если хотите использовать конкретный
        BASE_DIR / "NotoNaskhArabic-Regular.ttf",
        BASE_DIR / "NotoSansArabic-Regular.ttf",
        BASE_DIR / "NotoNastaliqUrdu-Regular.ttf",
        BASE_DIR / "arial.ttf",
        BASE_DIR / "tahoma.ttf",

        # Windows
        Path(r"C:\Windows\Fonts\NotoNaskhArabic-Regular.ttf"),
        Path(r"C:\Windows\Fonts\NotoSansArabic-Regular.ttf"),
        Path(r"C:\Windows\Fonts\arial.ttf"),
        Path(r"C:\Windows\Fonts\tahoma.ttf"),
        Path(r"C:\Windows\Fonts\times.ttf"),
        Path(r"C:\Windows\Fonts\segoeui.ttf"),

        # macOS
        Path("/Library/Fonts/Arial Unicode.ttf"),
        Path("/System/Library/Fonts/Supplemental/Arial Unicode.ttf"),
        Path("/System/Library/Fonts/Supplemental/Arial.ttf"),
        Path("/System/Library/Fonts/Supplemental/Tahoma.ttf"),

        # Linux
        Path("/usr/share/fonts/truetype/noto/NotoNaskhArabic-Regular.ttf"),
        Path("/usr/share/fonts/truetype/noto/NotoSansArabic-Regular.ttf"),
        Path("/usr/share/fonts/opentype/noto/NotoNaskhArabic-Regular.ttf"),
        Path("/usr/share/fonts/opentype/noto/NotoSansArabic-Regular.ttf"),
        Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"),
        Path("/usr/share/fonts/truetype/freefont/FreeSans.ttf"),
    ]

    for candidate in candidates:
        if candidate.exists():
            return candidate

    raise FileNotFoundError(
        "Не найден шрифт с поддержкой персидского алфавита. "
        "Установите Noto Naskh Arabic / Noto Sans Arabic или положите .ttf рядом с кодом. "
        "Также можно указать путь через переменную окружения LAB5_FONT."
    )


def render_symbol(symbol: str, font: ImageFont.FreeTypeFont) -> np.ndarray:
    """
    Рисует символ на белом фоне, обрезает белые поля и возвращает бинарное изображение:
    0   — черный пиксель,
    255 — белый пиксель.
    """

    canvas_w, canvas_h = CANVAS_SIZE

    image = Image.new("L", (canvas_w, canvas_h), color=255)
    draw = ImageDraw.Draw(image)

    bbox = draw.textbbox((0, 0), symbol, font=font)

    text_w = bbox[2] - bbox[0]
    text_h = bbox[3] - bbox[1]

    x = (canvas_w - text_w) // 2 - bbox[0]
    y = (canvas_h - text_h) // 2 - bbox[1]

    draw.text((x, y), symbol, fill=0, font=font)

    arr = np.asarray(image, dtype=np.uint8)

    black_mask = arr < BIN_THRESHOLD

    if not np.any(black_mask):
        raise RuntimeError(f"Символ {symbol!r} не отрисован. Проверьте шрифт.")

    ys, xs = np.where(black_mask)

    y0 = max(0, int(ys.min()) - TRIM_PADDING)
    y1 = min(arr.shape[0] - 1, int(ys.max()) + TRIM_PADDING)

    x0 = max(0, int(xs.min()) - TRIM_PADDING)
    x1 = min(arr.shape[1] - 1, int(xs.max()) + TRIM_PADDING)

    cropped = arr[y0:y1 + 1, x0:x1 + 1]

    binary = np.where(cropped < BIN_THRESHOLD, 0, 255).astype(np.uint8)

    return binary


def save_gray(array: np.ndarray, path: Path) -> None:
    Image.fromarray(array, mode="L").save(path)


def compute_features(
    index: int,
    symbol: str,
    binary: np.ndarray,
    template_file: str,
    profile_x_file: str,
    profile_y_file: str,
) -> tuple[SymbolFeatures, np.ndarray, np.ndarray]:
    """
    Рассчитывает признаки символа:
    - массу черного по четвертям;
    - удельную массу по четвертям;
    - центр тяжести;
    - нормированный центр тяжести;
    - осевые моменты инерции;
    - нормированные осевые моменты инерции;
    - профили X и Y.
    """

    # mask = 1 для черных пикселей, 0 для белых
    mask = (binary == 0).astype(np.uint8)

    h, w = mask.shape

    mid_y = h // 2
    mid_x = w // 2

    # Четверти изображения
    q1 = mask[:mid_y, :mid_x]
    q2 = mask[:mid_y, mid_x:]
    q3 = mask[mid_y:, :mid_x]
    q4 = mask[mid_y:, mid_x:]

    m_q1 = int(q1.sum())
    m_q2 = int(q2.sum())
    m_q3 = int(q3.sum())
    m_q4 = int(q4.sum())

    mass_total = int(mask.sum())

    # Площади четвертей
    a_q1 = max(1, q1.shape[0] * q1.shape[1])
    a_q2 = max(1, q2.shape[0] * q2.shape[1])
    a_q3 = max(1, q3.shape[0] * q3.shape[1])
    a_q4 = max(1, q4.shape[0] * q4.shape[1])

    # Удельные веса
    w_q1 = m_q1 / a_q1
    w_q2 = m_q2 / a_q2
    w_q3 = m_q3 / a_q3
    w_q4 = m_q4 / a_q4

    y_idx, x_idx = np.where(mask > 0)

    if y_idx.size == 0:
        xc = (w - 1) / 2.0
        yc = (h - 1) / 2.0
        ix = 0.0
        iy = 0.0
    else:
        # Центр тяжести
        xc = float(x_idx.mean())
        yc = float(y_idx.mean())

        # Осевые моменты инерции
        # Ix — относительно горизонтальной оси
        # Iy — относительно вертикальной оси
        ix = float(np.sum((y_idx - yc) ** 2))
        iy = float(np.sum((x_idx - xc) ** 2))

    # Нормированные координаты центра тяжести
    xc_norm = xc / max(1.0, float(w - 1))
    yc_norm = yc / max(1.0, float(h - 1))

    # Нормированные моменты инерции
    denom_ix = max(1.0, mass_total * (h ** 2))
    denom_iy = max(1.0, mass_total * (w ** 2))

    ix_norm = ix / denom_ix
    iy_norm = iy / denom_iy

    # Профили:
    # profile_x — сумма черных пикселей по столбцам
    # profile_y — сумма черных пикселей по строкам
    profile_x = mask.sum(axis=0).astype(np.int32)
    profile_y = mask.sum(axis=1).astype(np.int32)

    features = SymbolFeatures(
        index=index,
        symbol=symbol,
        unicode_code=f"U+{ord(symbol):04X}",
        width=w,
        height=h,
        mass_total=mass_total,

        m_q1=m_q1,
        m_q2=m_q2,
        m_q3=m_q3,
        m_q4=m_q4,

        w_q1=w_q1,
        w_q2=w_q2,
        w_q3=w_q3,
        w_q4=w_q4,

        xc=xc,
        yc=yc,
        xc_norm=xc_norm,
        yc_norm=yc_norm,

        ix=ix,
        iy=iy,
        ix_norm=ix_norm,
        iy_norm=iy_norm,

        template_file=template_file,
        profile_x_file=profile_x_file,
        profile_y_file=profile_y_file,
    )

    return features, profile_x, profile_y


def save_profile(profile: np.ndarray, axis_name: str, path: Path) -> None:
    """
    Сохраняет профиль в виде столбчатой диаграммы.
    """

    fig, ax = plt.subplots(figsize=(8, 3), dpi=120)

    x = np.arange(profile.size)

    ax.bar(x, profile, width=0.85, color="black")

    ax.set_title(f"Профиль {axis_name}")
    ax.set_xlabel("Координата")
    ax.set_ylabel("Количество черных пикселей")

    ax.xaxis.set_major_locator(MaxNLocator(integer=True, nbins=12))
    ax.yaxis.set_major_locator(MaxNLocator(integer=True))

    ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(path)
    plt.close(fig)


def save_csv(features: list[SymbolFeatures]) -> None:
    """
    Сохраняет скалярные признаки в CSV-файл с разделителем ';'.
    """

    header = [
        "index",
        "symbol",
        "unicode",
        "width",
        "height",
        "mass_total",

        "m_q1",
        "m_q2",
        "m_q3",
        "m_q4",

        "w_q1",
        "w_q2",
        "w_q3",
        "w_q4",

        "xc",
        "yc",
        "xc_norm",
        "yc_norm",

        "ix",
        "iy",
        "ix_norm",
        "iy_norm",

        "template_file",
        "profile_x_file",
        "profile_y_file",
    ]

    with CSV_PATH.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, delimiter=";")
        writer.writerow(header)

        for item in features:
            writer.writerow(
                [
                    item.index,
                    item.symbol,
                    item.unicode_code,
                    item.width,
                    item.height,
                    item.mass_total,

                    item.m_q1,
                    item.m_q2,
                    item.m_q3,
                    item.m_q4,

                    f"{item.w_q1:.6f}",
                    f"{item.w_q2:.6f}",
                    f"{item.w_q3:.6f}",
                    f"{item.w_q4:.6f}",

                    f"{item.xc:.6f}",
                    f"{item.yc:.6f}",
                    f"{item.xc_norm:.6f}",
                    f"{item.yc_norm:.6f}",

                    f"{item.ix:.6f}",
                    f"{item.iy:.6f}",
                    f"{item.ix_norm:.8f}",
                    f"{item.iy_norm:.8f}",

                    item.template_file,
                    item.profile_x_file,
                    item.profile_y_file,
                ]
            )


def write_report(features: list[SymbolFeatures], font_path: Path) -> None:
    """
    Создает markdown-отчет.
    Его можно открыть в VS Code или вставить данные в Word.
    """

    lines: list[str] = []

    lines.append("# Лабораторная работа №5")
    lines.append("## Выделение признаков символов")
    lines.append("")
    lines.append(f"### Вариант {VARIANT}: {ALPHABET_NAME}")
    lines.append("")
    lines.append("### Алфавит")
    lines.append("")
    lines.append(" ".join(SYMBOLS))
    lines.append("")
    lines.append("### Параметры генерации")
    lines.append("")
    lines.append(f"- Шрифт: `{font_path.name}`")
    lines.append(f"- Размер шрифта: `{FONT_SIZE}`")
    lines.append(f"- Количество символов: `{len(SYMBOLS)}`")
    lines.append("- Принцип сохранения: `1 символ = 1 файл`.")
    lines.append("- Белые поля вокруг символов обрезаются автоматически.")
    lines.append("")
    lines.append("### Формулы признаков")
    lines.append("")
    lines.append("```text")
    lines.append("M_q = sum I_b(x, y) по четверти q")
    lines.append("w_q = M_q / S_q")
    lines.append("xc = (1 / M) * sum x * I_b(x, y)")
    lines.append("yc = (1 / M) * sum y * I_b(x, y)")
    lines.append("xc_norm = xc / (W - 1)")
    lines.append("yc_norm = yc / (H - 1)")
    lines.append("Ix = sum (y - yc)^2 * I_b(x, y)")
    lines.append("Iy = sum (x - xc)^2 * I_b(x, y)")
    lines.append("Ix_norm = Ix / (M * H^2)")
    lines.append("Iy_norm = Iy / (M * W^2)")
    lines.append("profile_X(x) = sum_y I_b(x, y)")
    lines.append("profile_Y(y) = sum_x I_b(x, y)")
    lines.append("```")
    lines.append("")
    lines.append("Где `I_b(x, y) = 1` для черного пикселя и `0` для белого.")
    lines.append("")
    lines.append("### Результаты генерации символов и профилей")
    lines.append("")
    lines.append("| № | Символ | Unicode | Эталон | Профиль X | Профиль Y |")
    lines.append("|:--:|:------:|:------:|:------:|:---------:|:---------:|")

    for item in features:
        lines.append(
            f"| {item.index} | {item.symbol} | `{item.unicode_code}` | "
            f"![t](src/templates/{item.template_file}) | "
            f"![px](src/profiles/{item.profile_x_file}) | "
            f"![py](src/profiles/{item.profile_y_file}) |"
        )

    lines.append("")
    lines.append("### Табличные признаки")
    lines.append("")
    lines.append(f"- Скалярные признаки сохранены в CSV-файл: `{CSV_PATH.relative_to(BASE_DIR)}`")
    lines.append("- Разделитель в CSV-файле: `;`.")
    lines.append("- Профили X и Y сохранены в виде PNG-диаграмм.")
    lines.append("")
    lines.append("### Вывод")
    lines.append("")
    lines.append(
        "Для персидского алфавита сгенерированы эталонные изображения символов, "
        "рассчитаны массы черного по четвертям, удельные веса, координаты центра тяжести, "
        "нормированные координаты центра тяжести, осевые моменты инерции, "
        "нормированные моменты инерции, а также построены профили X и Y. "
        "Результаты сохранены в файлы и могут быть использованы в следующих лабораторных работах."
    )

    REPORT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    setup_dirs()

    font_path = find_font_path()
    font = ImageFont.truetype(str(font_path), size=FONT_SIZE)

    features: list[SymbolFeatures] = []

    for idx, symbol in enumerate(SYMBOLS, start=1):
        unicode_code = f"U{ord(symbol):04X}"
        base_name = f"sym_{idx:02d}_{unicode_code}"

        template_file = f"{base_name}.bmp"
        profile_x_file = f"{base_name}_profile_x.png"
        profile_y_file = f"{base_name}_profile_y.png"

        binary = render_symbol(symbol, font)

        # Сохраняем эталонное изображение
        src_template_path = TEMPLATES_DIR / template_file
        save_gray(binary, src_template_path)

        # Копия в results
        shutil.copy2(src_template_path, RESULTS_TEMPLATES_DIR / template_file)

        # Считаем признаки
        item, profile_x, profile_y = compute_features(
            index=idx,
            symbol=symbol,
            binary=binary,
            template_file=template_file,
            profile_x_file=profile_x_file,
            profile_y_file=profile_y_file,
        )

        features.append(item)

        # Сохраняем профили
        src_profile_x_path = PROFILES_DIR / profile_x_file
        src_profile_y_path = PROFILES_DIR / profile_y_file

        save_profile(profile_x, "X", src_profile_x_path)
        save_profile(profile_y, "Y", src_profile_y_path)

        shutil.copy2(src_profile_x_path, RESULTS_PROFILES_DIR / profile_x_file)
        shutil.copy2(src_profile_y_path, RESULTS_PROFILES_DIR / profile_y_file)

    save_csv(features)
    write_report(features, font_path=font_path)

    print("Лабораторная работа №5 выполнена.")
    print(f"Вариант: {VARIANT} ({ALPHABET_NAME})")
    print(f"Количество символов: {len(SYMBOLS)}")
    print(f"Шрифт: {font_path}")
    print(f"CSV: {CSV_PATH}")
    print(f"Отчет: {REPORT_PATH}")
    print(f"Эталоны и профили для отчета: {SRC_DIR}")
    print(f"Полные результаты: {RESULTS_DIR}")


if __name__ == "__main__":
    main()