# Лабораторная работа №5
## Выделение признаков символов

### Вариант 6: Персидский алфавит

### Алфавит

ا ب پ ت ث ج چ ح خ د ذ ر ز ژ س ش ص ض ط ظ ع غ ف ق ک گ ل م ن و ه ی

### Параметры генерации

- Шрифт: `NotoNaskhArabic-Regular.ttf`
- Размер шрифта: `96`
- Количество символов: `32`
- Принцип сохранения: `1 символ = 1 файл`.
- Белые поля вокруг символов обрезаются автоматически.

### Формулы признаков

```text
M_q = sum I_b(x, y) по четверти q
w_q = M_q / S_q
xc = (1 / M) * sum x * I_b(x, y)
yc = (1 / M) * sum y * I_b(x, y)
xc_norm = xc / (W - 1)
yc_norm = yc / (H - 1)
Ix = sum (y - yc)^2 * I_b(x, y)
Iy = sum (x - xc)^2 * I_b(x, y)
Ix_norm = Ix / (M * H^2)
Iy_norm = Iy / (M * W^2)
profile_X(x) = sum_y I_b(x, y)
profile_Y(y) = sum_x I_b(x, y)
```

Где `I_b(x, y) = 1` для черного пикселя и `0` для белого.

### Результаты генерации символов и профилей

| № | Символ | Unicode | Эталон | Профиль X | Профиль Y |
|:--:|:------:|:------:|:------:|:---------:|:---------:|
| 1 | ا | `U+0627` | ![t](src/templates/sym_01_U0627.bmp) | ![px](src/profiles/sym_01_U0627_profile_x.png) | ![py](src/profiles/sym_01_U0627_profile_y.png) |
| 2 | ب | `U+0628` | ![t](src/templates/sym_02_U0628.bmp) | ![px](src/profiles/sym_02_U0628_profile_x.png) | ![py](src/profiles/sym_02_U0628_profile_y.png) |
| 3 | پ | `U+067E` | ![t](src/templates/sym_03_U067E.bmp) | ![px](src/profiles/sym_03_U067E_profile_x.png) | ![py](src/profiles/sym_03_U067E_profile_y.png) |
| 4 | ت | `U+062A` | ![t](src/templates/sym_04_U062A.bmp) | ![px](src/profiles/sym_04_U062A_profile_x.png) | ![py](src/profiles/sym_04_U062A_profile_y.png) |
| 5 | ث | `U+062B` | ![t](src/templates/sym_05_U062B.bmp) | ![px](src/profiles/sym_05_U062B_profile_x.png) | ![py](src/profiles/sym_05_U062B_profile_y.png) |
| 6 | ج | `U+062C` | ![t](src/templates/sym_06_U062C.bmp) | ![px](src/profiles/sym_06_U062C_profile_x.png) | ![py](src/profiles/sym_06_U062C_profile_y.png) |
| 7 | چ | `U+0686` | ![t](src/templates/sym_07_U0686.bmp) | ![px](src/profiles/sym_07_U0686_profile_x.png) | ![py](src/profiles/sym_07_U0686_profile_y.png) |
| 8 | ح | `U+062D` | ![t](src/templates/sym_08_U062D.bmp) | ![px](src/profiles/sym_08_U062D_profile_x.png) | ![py](src/profiles/sym_08_U062D_profile_y.png) |
| 9 | خ | `U+062E` | ![t](src/templates/sym_09_U062E.bmp) | ![px](src/profiles/sym_09_U062E_profile_x.png) | ![py](src/profiles/sym_09_U062E_profile_y.png) |
| 10 | د | `U+062F` | ![t](src/templates/sym_10_U062F.bmp) | ![px](src/profiles/sym_10_U062F_profile_x.png) | ![py](src/profiles/sym_10_U062F_profile_y.png) |
| 11 | ذ | `U+0630` | ![t](src/templates/sym_11_U0630.bmp) | ![px](src/profiles/sym_11_U0630_profile_x.png) | ![py](src/profiles/sym_11_U0630_profile_y.png) |
| 12 | ر | `U+0631` | ![t](src/templates/sym_12_U0631.bmp) | ![px](src/profiles/sym_12_U0631_profile_x.png) | ![py](src/profiles/sym_12_U0631_profile_y.png) |
| 13 | ز | `U+0632` | ![t](src/templates/sym_13_U0632.bmp) | ![px](src/profiles/sym_13_U0632_profile_x.png) | ![py](src/profiles/sym_13_U0632_profile_y.png) |
| 14 | ژ | `U+0698` | ![t](src/templates/sym_14_U0698.bmp) | ![px](src/profiles/sym_14_U0698_profile_x.png) | ![py](src/profiles/sym_14_U0698_profile_y.png) |
| 15 | س | `U+0633` | ![t](src/templates/sym_15_U0633.bmp) | ![px](src/profiles/sym_15_U0633_profile_x.png) | ![py](src/profiles/sym_15_U0633_profile_y.png) |
| 16 | ش | `U+0634` | ![t](src/templates/sym_16_U0634.bmp) | ![px](src/profiles/sym_16_U0634_profile_x.png) | ![py](src/profiles/sym_16_U0634_profile_y.png) |
| 17 | ص | `U+0635` | ![t](src/templates/sym_17_U0635.bmp) | ![px](src/profiles/sym_17_U0635_profile_x.png) | ![py](src/profiles/sym_17_U0635_profile_y.png) |
| 18 | ض | `U+0636` | ![t](src/templates/sym_18_U0636.bmp) | ![px](src/profiles/sym_18_U0636_profile_x.png) | ![py](src/profiles/sym_18_U0636_profile_y.png) |
| 19 | ط | `U+0637` | ![t](src/templates/sym_19_U0637.bmp) | ![px](src/profiles/sym_19_U0637_profile_x.png) | ![py](src/profiles/sym_19_U0637_profile_y.png) |
| 20 | ظ | `U+0638` | ![t](src/templates/sym_20_U0638.bmp) | ![px](src/profiles/sym_20_U0638_profile_x.png) | ![py](src/profiles/sym_20_U0638_profile_y.png) |
| 21 | ع | `U+0639` | ![t](src/templates/sym_21_U0639.bmp) | ![px](src/profiles/sym_21_U0639_profile_x.png) | ![py](src/profiles/sym_21_U0639_profile_y.png) |
| 22 | غ | `U+063A` | ![t](src/templates/sym_22_U063A.bmp) | ![px](src/profiles/sym_22_U063A_profile_x.png) | ![py](src/profiles/sym_22_U063A_profile_y.png) |
| 23 | ف | `U+0641` | ![t](src/templates/sym_23_U0641.bmp) | ![px](src/profiles/sym_23_U0641_profile_x.png) | ![py](src/profiles/sym_23_U0641_profile_y.png) |
| 24 | ق | `U+0642` | ![t](src/templates/sym_24_U0642.bmp) | ![px](src/profiles/sym_24_U0642_profile_x.png) | ![py](src/profiles/sym_24_U0642_profile_y.png) |
| 25 | ک | `U+06A9` | ![t](src/templates/sym_25_U06A9.bmp) | ![px](src/profiles/sym_25_U06A9_profile_x.png) | ![py](src/profiles/sym_25_U06A9_profile_y.png) |
| 26 | گ | `U+06AF` | ![t](src/templates/sym_26_U06AF.bmp) | ![px](src/profiles/sym_26_U06AF_profile_x.png) | ![py](src/profiles/sym_26_U06AF_profile_y.png) |
| 27 | ل | `U+0644` | ![t](src/templates/sym_27_U0644.bmp) | ![px](src/profiles/sym_27_U0644_profile_x.png) | ![py](src/profiles/sym_27_U0644_profile_y.png) |
| 28 | م | `U+0645` | ![t](src/templates/sym_28_U0645.bmp) | ![px](src/profiles/sym_28_U0645_profile_x.png) | ![py](src/profiles/sym_28_U0645_profile_y.png) |
| 29 | ن | `U+0646` | ![t](src/templates/sym_29_U0646.bmp) | ![px](src/profiles/sym_29_U0646_profile_x.png) | ![py](src/profiles/sym_29_U0646_profile_y.png) |
| 30 | و | `U+0648` | ![t](src/templates/sym_30_U0648.bmp) | ![px](src/profiles/sym_30_U0648_profile_x.png) | ![py](src/profiles/sym_30_U0648_profile_y.png) |
| 31 | ه | `U+0647` | ![t](src/templates/sym_31_U0647.bmp) | ![px](src/profiles/sym_31_U0647_profile_x.png) | ![py](src/profiles/sym_31_U0647_profile_y.png) |
| 32 | ی | `U+06CC` | ![t](src/templates/sym_32_U06CC.bmp) | ![px](src/profiles/sym_32_U06CC_profile_x.png) | ![py](src/profiles/sym_32_U06CC_profile_y.png) |

### Табличные признаки

- Скалярные признаки сохранены в CSV-файл: `results/features.csv`
- Разделитель в CSV-файле: `;`.
- Профили X и Y сохранены в виде PNG-диаграмм.

