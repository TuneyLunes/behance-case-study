# Кейс для Behance: скилл для ИИ-агента

**Готовый кейс для Behance из вашего дизайн-проекта.** Агент расспрашивает о проекте, пишет историю, верстает кадры 4:3 кодом, делает гифки, обложку-фото, заголовок и теги. Потом загружает всё через редактор Behance в вашем браузере.

Работает в Claude Code, Codex и других агентах, которые читают `SKILL.md`. Бесплатно, лицензия MIT.

![Кейс AKSI MEADERY, собранный этим скиллом, кадр за кадром](docs/demo.gif)

Автор — **Алексей Бородин**, дизайнер логотипов и фирменного стиля из Ростова-на-Дону. Подробно и с примерами: **[logo-rostov.ru/skill-behance](https://logo-rostov.ru/skill-behance)** · Портфолио: [behance.net/borodin](https://www.behance.net/borodin) · [English](README.md)

## Быстрый старт

**1. Установите** в Claude Code:

```
/plugin marketplace add TuneyLunes/behance-case-study
/plugin install behance-case-study@logo-rostov
```

Другие способы — ниже, в разделе «Установка».

**2. Откройте с агентом папку проекта**: финальные файлы, ранние варианты, фото напечатанного.

**3. Скажите:**

> Сделай кейс для Behance из этого проекта

Сначала агент задаст несколько вопросов: что показать, какая была ваша роль, с чего начался проект. Потом соберёт страницу кейса и покажет её вам. На Behance ничего не уйдёт без вашего слова.

## Кейсы, собранные по нему

Четыре разных проекта, каждый — полный кейс на Behance. Нажмите на картинку, чтобы открыть.

| | |
|---|---|
| [![AKSI MEADERY](docs/example-aksi-cover.jpg)](https://www.behance.net/gallery/158172037/AKSI-MEADERY-mead-label-design) | [![РТА](docs/example-rta.jpg)](https://www.behance.net/gallery/259994709/RTA) |
| **[AKSI MEADERY](https://www.behance.net/gallery/158172037/AKSI-MEADERY-mead-label-design)**: этикетки медовухи. Старый проект со стоковыми мокапами, пересобран на том же месте с гифками и обложкой-фото | **[РТА](https://www.behance.net/gallery/259994709/RTA)**: логотип и брендбук агрокомпании |
| [![MAXWELL Sim Racing](docs/example-maxwell.jpg)](https://www.behance.net/gallery/258102965/MAXWELL-Sim-Racing-Brand-Identity) | [![190 000](docs/example-190000.jpg)](https://www.behance.net/gallery/257563709/190-000-a-mobile-RPG-built-with-a-studio-of-AI-agents) |
| **[MAXWELL Sim Racing](https://www.behance.net/gallery/258102965/MAXWELL-Sim-Racing-Brand-Identity)**: фирменный стиль клуба симрейсинга, от логотипа до симуляторов, мерча и сайтов | **[190 000](https://www.behance.net/gallery/257563709/190-000-a-mobile-RPG-built-with-a-studio-of-AI-agents)**: мобильная RPG; в кейсе интерфейс игры, арт и то, как она сделана |

![Кадры кейса AKSI MEADERY](docs/example-aksi-frames.jpg)

## Что делает агент

1. **Спрашивает**: что показать, на каких языках, ваша роль, с чего начался проект. Факты, цифры и клиентов не выдумывает.
2. **Пишет историю**: задача, поиск, было и стало, правила системы, носители, финал с контактами.
3. **Верстает кадры** в стиле проекта. Каждый кадр 4:3 и масштабируется как картинка. Два языка на одной странице.
4. **Режет** страницу на кадры 1920 px и проверяет её на ширинах 1400 и 390.
5. **Делает гифки**: на Behance они играют сами и по кругу, а видео попадает в плеер 16:9 без автозапуска.
6. **Делает обложку**: одна сочная фотография или рендер, знак на настоящем предмете, без подписей.
7. **Пишет поля**: заголовок (до 55 знаков, иначе Behance не сохранит), описание, теги, категории.
8. **Загружает** через редактор Behance, где вы вошли. Проверяет, что каждый файл дошёл и кадры стоят по порядку. Сохраняет черновик, публикует только по вашему слову.

## Установка

**Claude Code, плагином:**

```
/plugin marketplace add TuneyLunes/behance-case-study
/plugin install behance-case-study@logo-rostov
```

**Claude Code, личным скиллом:**

```bash
git clone https://github.com/TuneyLunes/behance-case-study ~/.claude/skills/behance-case-study
```

**Skills CLI:**

```bash
npx skills add TuneyLunes/behance-case-study
```

**Codex:**

```bash
git clone https://github.com/TuneyLunes/behance-case-study ~/.codex/skills/behance-case-study
```

**Вручную:** скачайте [архив](https://github.com/TuneyLunes/behance-case-study/archive/refs/heads/main.zip) и положите папку в папку скиллов вашего агента.

### Что нужно

- Python 3.10+, `pip install playwright pillow` и `playwright install chromium`. Агент поставит их сам, если разрешите.
- `python scripts/check_setup.py` покажет, что уже стоит, а чего не хватает.
- ffmpeg для гифок.
- Для загрузки — агент, который умеет управлять вашим браузером (например, Claude in Chrome). Без этого скилл подготовит файлы и пошаговый список, загрузите сами.

## Ограничения

- Открытого API у Behance нет. Загрузка идёт через страницу редактора и может сломаться, когда Behance его поменяет. Файлы всё равно будут готовы, их можно загрузить вручную.
- Только свои работы: стоковые мокапы и чужие картинки скилл не использует.

## Обратная связь

Нашли ошибку или есть идея — [напишите в Issues](https://github.com/TuneyLunes/behance-case-study/issues/new/choose). Если скилл помог, поставьте звезду: так его найдут другие дизайнеры.

## Лицензия

MIT. Если используете в своей работе, ссылка на [logo-rostov.ru/skill-behance](https://logo-rostov.ru/skill-behance) будет приятна.
