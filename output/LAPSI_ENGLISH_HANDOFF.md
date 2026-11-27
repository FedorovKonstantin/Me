# Lapsi English — передача проекта

Этот файл — всё, что нужно, чтобы продолжить работу в новом (локальном) проекте Claude Code.
Можно просто дать его Claude в первом сообщении: «Прочитай LAPSI_ENGLISH_HANDOFF.md и продолжим».

---

## 1. Суть проекта

- Новый Instagram-аккаунт **@lapsiEnglish**: короткие вертикальные Reels (9:16) для изучающих английский. Формат: **одно слово в день**.
- Маскот: маленький пингвин **Lapsi** (произносится «ЛЭП-си», /ˈlæpsi/), с **синим рюкзаком** и **красным шарфом**. Никаких людей в роликах.
- Общение с пользователем: **на русском**. Контент роликов: **на английском**.
- Тон: спокойный, тёплый, «премиальный», чуть смешной. Призыв к действию: **мягкий, «не в лоб»**.
- Подпись каждого ролика в конце: **«See you tomorrow»**.

## 2. Утверждённый эталон

**`hesitate-reel.mp4`** (без музыки), 35,5 с, 1080×1920, 30 fps, H.264 + AAC, громкость ≈ −16.8 LUFS.
Исходник анимации: `hesitate-reel.html`.

### Структура ролика (шаблон для новых слов)

| Время | Голос (narrator) | На экране |
|---|---|---|
| 0–2 с | «Can't decide?» | ХУК: крупный заголовок «Can't decide?», пингвин сразу виден и смешно замер: крылья тянутся к обеим дверям, лапка поднята, глаза бегают, двери поочерёдно светятся, капля пота |
| 2–4 с | «That's when you… hesitate.» | Заголовок → слово **hesitate**, под ним `verb /ˈhez.ɪ.teɪt/` |
| 4–8 с | «Hesitate means… to pause, because you are not sure what to do.» | Под сценой по словам: «to pause because you are not sure what to do» (ключевые слова бирюзовые) |
| 8–13 с | «The penguin looks at one door…» | Смотрит на синюю дверь, шаг, тянется, замирает, отдёргивает крыло |
| 13–16 с | «…then the other. He still can't choose.» | Зелёная дверь, шаг, замер, чешет голову, «?», отдёргивает крыло |
| 16–20 с | «Finally… he makes a choice.» | Вдох (кольцо), идёт вразвалку к зелёной двери, она медленно открывается, тёплый жёлтый свет, радостный прыжок |
| 20–25 с | «For example… She hesitated before opening the message.» | Сцена уезжает вверх; пример по словам, «hesitated» подчёркнуто маркером; конверт с «думающими» точками, открывается после «message» |
| 25–29,5 с | «Hesitate.» «Unsure.» «Pause.» «Choose.» | Крупно слово + три значка-иконки unsure → pause → choose, каждая появляется вместе с голосом |
| 29,5–35,5 с | «One new word a day… with Lapsi. See you tomorrow!» | Мягкий CTA: Lapsi выходит в центр и машет; «See you tomorrow»; «a new word every day with **Lapsi**»; контурная кнопка «+ follow @lapsiEnglish» (без нажатия и мигания) |

Для нового слова меняются: хук-вопрос, слово, часть речи, IPA, определение, история с действием, пример, три значка повтора. Финал (CTA) — одинаковый во всех роликах.

## 3. Визуальный стиль (не менять)

- Мягкий минималистичный **2.5D-мультяшный** стиль: плоские формы с мягким объёмом (градиенты), скруглённые формы, мягкие размытые тени, лёгкий параллакс и медленный «наезд» камеры.
- Фон: светлый серо-голубой (радиальный градиент `#EDF2F5` → `#D9E3E9`).
- Сцена: **белая овальная платформа** («островок»), **синяя дверь слева** (`#B2C8DD`→`#7F9DBA`), **мятно-зелёная справа** (`#AAD6C7`→`#6DA895`), тёплый жёлтый свет из двери.
- Цвета: текст `#17323D`, второстепенный `#5F7A87`, акцент бирюзовый `#1F8A84`, жёлтый маркер `#F2C25E`, шарф `#F4646A`→`#C92F3C`, рюкзак `#66AAF2`→`#2D6AC0`.
- Шрифт: **Outfit** (Google Fonts), веса 400/500/600.
- Весь текст внутри безопасной зоны Reels: 90 px по бокам, 230 px сверху, 400 px снизу. Рамку зоны **не показывать**.
- Без логотипов, водяных знаков, лишних объектов и персонажей.

## 4. Звук

- Голос: **Kokoro TTS**, голос `af_heart` (тёплый женский), скорость 0.86–0.95, `lang="en-us"`. Проверять фонемы ключевого слова (`k.tokenizer.phonemize(...)`), для hesitate: `hˈɛzᵻtˌeɪt`.
- **Музыки нет** (версия с музыкой `hesitate-reel-music.mp4` пробовалась, пользователю больше нравится без музыки).
- Тонкий звуковой дизайн (синтез на numpy): мягкие «буп» при взглядах, тики на замираниях, шаги/шорох при переносе веса, почёсывание, «вжух», щелчок + мягкий скрип двери, тёплый перезвон из трёх нот (до мажор) на свет, мягкие «поп» на иконках.
- Голос примерно на 11 дБ громче эффектов, эффекты приглушаются под голосом (ducking). Итог около −16…−17 LUFS.

## 5. Как это технически собирается

1. **Анимация**: один HTML-файл, сцена 1080×1920 (SVG + HTML-текст). Всё состояние кадра — чистая функция `render(t)` от времени по ключевым кадрам (`T = { трек: [[время, значение], …] }`). `window.__seek(t)` ставит кадр. Открыть с `#render` → сцена в полный размер без панели управления.
2. **Кадры**: `tools/render_frames.js` (Playwright/Chromium) делает 30 скриншотов в секунду в папку `fr/`.
3. **Голос**: Kokoro генерирует фразы в `tts/h*.wav` (скрипт генерации — пример ниже).
4. **Звук**: `tools/mix_audio.py` (numpy + soundfile) ставит фразы по времени, синтезирует эффекты, делает ducking → `tts/mixr3.wav`.
5. **Видео**:
   ```
   ffmpeg -y -framerate 30 -i fr/f%04d.png -i tts/mixr3.wav -c:v libx264 -pix_fmt yuv420p -crf 18 -preset slow -c:a aac -b:a 192k -shortest -movflags +faststart hesitate-reel.mp4
   ```

Пример генерации голоса:
```python
import soundfile as sf
from kokoro_onnx import Kokoro
k = Kokoro("kokoro.onnx", "voices.bin")
a, sr = k.create("That's when you... hesitate.", voice="af_heart", speed=0.86, lang="en-us")
sf.write("tts/h1.wav", a, sr)
```

## 6. Установка на Windows (локальный проект)

1. Python 3.11+ и Node.js 20+.
2. `pip install kokoro-onnx soundfile numpy`
3. Модели Kokoro (положить рядом со скриптами):
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx (сохранить как `kokoro.onnx`)
   - https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin (как `voices.bin`)
4. `npm i playwright` и `npx playwright install chromium`
5. ffmpeg: `winget install ffmpeg` (или скачать с ffmpeg.org и добавить в PATH).
6. В скрипте рендера путь `file://` + `process.cwd()` на Windows: лучше заменить на `require('url').pathToFileURL('hesitate-reel.html').href + '#render'`.

## 7. Файлы

- `hesitate-reel.mp4` — **утверждённый финальный ролик** (без музыки)
- `hesitate-reel.html` — исходник анимации (шаблон для следующих слов)
- `hesitate-reel-music.mp4`, `lapsi-music.py` — вариант с музыкой (отклонён, для справки)
- `tools/render_frames.js`, `tools/mix_audio.py` — рендер кадров и сведение звука
- `hesitate-20s*.{html,mp4}`, `hesitate-7s.*`, `hesitate-hook-intro.html` — ранние версии (история)
- Репозиторий: github.com/FedorovKonstantin/Me, ветка `claude/cool-bell-ezv4jf`, папка `output/`

## 8. Что дальше

- Следующие слова по тому же шаблону (идеи: *procrastinate, curious, overwhelmed, brave, confused, relieved*).
- Оформление профиля — см. раздел 9 (начато в отдельной сессии, продолжать вместе с роликами).

## 9. Оформление Instagram-профиля

### Решения пользователя
- Аудитория: **все подряд** (не только русскоязычные). Все подписи, био и текст на картинках: **на английском**.
- Уровень зрителей: **B1 и выше**.
- Картинки для профиля рисуются **генератором изображений по промптам** (ниже). Пользователь прикладывает к ним **своё фото пингвина** как референс.

### Правила оформления
- Всё в одном стиле с роликами: мягкий 2.5D, серо-голубой фон, бирюзовый акцент `#1F8A84`, тёплый жёлтый свет, Lapsi с синим рюкзаком и красным шарфом.
- **Текст на обложках не поручать генератору**: он искажает буквы. Генератор рисует картинку с пустым местом, текст накладывается шрифтом **Outfit**.
- Все промпты отправлять **по очереди в одном чате** генератора, начиная с листа персонажа. Так персонаж получается одинаковым.
- **Аватарка**: голова и плечи Lapsi крупно, по центру, шарф и лямка рюкзака видны, лицо примерно 60% кадра. Должна читаться в маленьком кружке.
- **Обложки Reels**: 9:16, верхняя-средняя часть (25–55% высоты) пустая под крупное слово. Всё важное в центральной зоне 3:4: сетка профиля обрезает края. Разные позы Lapsi, чтобы сетка не была однообразной.
- **Поле «Имя» профиля** участвует в поиске, туда добавить ключевые слова, например *Lapsi · English word a day*.
- Тон био и подписей такой же, как у роликов: спокойный, тёплый, без давления.

### Рубрики (предложены, пока не утверждены)
Они же разделы Highlights и форматы будущих роликов:

| Highlight | Что внутри | Иконка |
|---|---|---|
| Words | слово дня | раскрытая книжка |
| Mix-ups | похожие слова (affect/effect) | две двери, синяя и мятная |
| Phrasal | фразовые глаголы | два кусочка пазла |
| Say it better | «вместо very good скажи…» | облачко речи со звёздочкой |
| Quiz | мини-тесты | знак вопроса |
| Lapsi | о проекте и маскоте | рюкзак с шарфом |

### Промпты для генератора изображений

**0. Лист персонажа** (первым, вместе с фото пингвина):
```
Use the attached penguin photo as a reference for the character's proportions and face.

Create a character sheet for "Lapsi" — a small, cute baby penguin mascot.
Style: soft minimalist 2.5D cartoon, smooth rounded shapes, gentle soft shading, no harsh outlines, clean and calm, like a premium kids' app illustration.
Character: round chubby body, dark navy-charcoal back (#17323D), white belly, small orange beak and feet, big friendly dark eyes with a white highlight, light pink blush on cheeks (#F5A3A3).
Accessories: a small blue backpack (#3B7ED2) and a cozy red knitted scarf.
Show: front view, 3/4 view, side view, and back view (backpack visible), plus 4 facial expressions: calm smile, curious, thinking, happy waving.
Background: plain light grey-blue (#E3EDF0). No text.
```

**1. Аватарка** (попросить 3–4 варианта):
```
Same Lapsi penguin character, same style as the character sheet.
Close-up portrait: head and upper body, centered, slightly 3/4 turned, calm warm smile, looking at the viewer. Red scarf clearly visible, one backpack strap visible on the shoulder.
Soft warm yellow light from the upper left (#F7C66A glow), gentle rim light.
Background: smooth light grey-blue gradient (#E3EDF0 to #C7D5DC), nothing else.
Composition for a circular Instagram profile crop: the face fills about 60% of the frame, generous even padding, nothing important near the corners.
Square 1:1, high resolution, no text.
```

**2. Шаблон обложки Reels 9:16** (3–4 варианта с разными позами: думает, машет, выглядывает из двери, читает книжку):
```
Same Lapsi penguin and style.
Vertical 9:16 scene: a minimalist room with a light grey-blue background (#E3EDF0), a white oval platform on the floor, and two doors in the back — one blue (#3B7ED2), one mint (#5CC8BF). Warm yellow light softly glowing.
Lapsi stands on the platform in the lower third, full body, curious expression, holding a backpack strap.
Leave the upper-middle part of the image (from 25% to 55% of the height) completely empty and calm — space for a big title word that will be added later.
Keep all key elements inside the central 3:4 area, because the profile grid crops the edges.
No text, no letters.
```

**3. Обложки Highlights** (набор из 6):
```
Create a set of 6 matching Instagram Highlight cover icons in the same soft 2.5D style as Lapsi.
Each icon: a simple rounded object centered on a solid light grey-blue circle background (#E3EDF0), soft shadow, accent color teal (#1F8A84) with touches of warm yellow (#F7C66A) and red (#E0524A) like Lapsi's scarf.
Icons:
1. an open book
2. two small doors side by side, blue and mint
3. two puzzle pieces clicking together
4. a speech bubble with a small sparkle
5. a rounded question mark
6. Lapsi's small blue backpack with a red scarf tied on it
Same size, same lighting, same line weight across all six. Square 1:1 each, generous padding for circular crop. No text.
```
Вариант: на каждой иконке маленький Lapsi держит предмет. Это милее, но в мелком кружке читается хуже.

### Что осталось сделать
1. Сгенерировать картинки по промптам, выбрать аватарку.
2. Наложить текст шрифтом Outfit на обложки Reels и Highlights.
3. Собрать макет сетки профиля и проверить, как он смотрится.
4. Написать имя профиля и 3–4 варианта био на английском.
5. Утвердить рубрики.
