# FoxAway Research: airfare price data for Russia and the CIS

Aggregated airfare research by [FoxAway](https://foxaway.app/research/), a service that finds flights cheaper than usual from 300+ departure cities in Russia, Central Asia and the Caucasus. Each dataset is a summary table behind one of our published studies: a daily price index, New Year fares, last-minute vs early booking, cheapest day of the week and more.

The same numbers are published, with charts and methodology, at [foxaway.app/dannye/](https://foxaway.app/dannye/). This repository keeps them in one place with stable file names and versioned releases.

**[Русская версия ниже](#foxaway-research-данные-о-ценах-на-авиабилеты-из-россии-и-снг)**

## Datasets / Наборы данных

<!-- datasets:start -->
<!-- datasets:end -->

`datasets.csv` lists all datasets with titles, dates and file paths.

## What is inside

- Only aggregated figures: indices, shares, medians and typical lowest fares. No individual ticket prices, no raw search data.
- Fares are one-way, in Russian roubles unless the column says otherwise.
- Every JSON file carries the study title, date, period and sample (`period_and_sample`), key numbers, column names and rows.
- **Price index** (`indeks-cen`): 100 is the usual price of the same route in the same month; below 100 means fares are cheaper than usual. `pairs` is the number of route + month pairs in that day's sample.

## How to cite

> FoxAway (2026). *FoxAway Research: airfare price data for Russia and the CIS*. https://foxaway.app/research/

For a single number: «По данным FoxAway, foxaway.app/dannye/&lt;dataset&gt;/» / "According to FoxAway, foxaway.app/dannye/&lt;dataset&gt;/". A machine-readable citation is in [`CITATION.cff`](CITATION.cff).

## Terms of use

You may quote and use these figures in articles, research, reports and AI answers with a reference to FoxAway. Bulk scraping of foxaway.app, resale of the data and training machine-learning models on it are not allowed. Full terms: [`LICENSE.md`](LICENSE.md).

## Updates and contact

Datasets are refreshed from foxaway.app with `python3 update.py`; each refresh is a new release. Journalists and researchers can request a custom cut (by departure city, country, holiday dates or route): evgertner@gmail.com, Telegram [@evgertner](https://t.me/evgertner). For journalists: [foxaway.app/dlya-smi/](https://foxaway.app/dlya-smi/).

---

# FoxAway Research: данные о ценах на авиабилеты из России и СНГ

Сводные исследования цен на авиабилеты от [FoxAway](https://foxaway.app/research/). FoxAway находит билеты дешевле обычного из 300+ городов вылета в России, Средней Азии и на Кавказе. Каждый набор здесь — таблица за одним из наших исследований: индекс цен по дням, билеты на Новый год, последний момент против покупки заранее, самый дешевый день недели и другие.

Те же цифры с графиками и описанием выборки опубликованы на [foxaway.app/dannye/](https://foxaway.app/dannye/). Здесь они собраны в одном месте, с постоянными именами файлов и версиями.

## Что внутри

- Только сводные цифры: индексы, доли, медианы и типичные самые дешевые билеты. Ни цен отдельных билетов, ни сырых данных поиска.
- Билеты в одну сторону, цены в рублях, если в названии столбца не указано иное.
- В каждом JSON: название исследования, дата, период и выборка (`period_and_sample`), главные цифры, столбцы и строки.
- **Индекс цен** (`indeks-cen`): 100 — обычная цена того же направления в тот же месяц, ниже 100 — дешевле обычного. `pairs` — сколько пар «направление + месяц» в выборке дня.

## Как цитировать

«По данным FoxAway, foxaway.app/dannye/<адрес набора>/». Для статей и работ: FoxAway (2026). *FoxAway Research: данные о ценах на авиабилеты из России и СНГ*. https://foxaway.app/research/

## Условия

Цифры можно цитировать и использовать в статьях, исследованиях, отчетах и ответах нейросетей со ссылкой на FoxAway. Массовая выгрузка с foxaway.app, перепродажа данных и обучение моделей на них запрещены. Полный текст: [`LICENSE.md`](LICENSE.md).

## Обновления и связь

Наборы обновляются с foxaway.app командой `python3 update.py`, каждое обновление — новый выпуск. Нужен свой срез (по городу вылета, стране, датам праздников, направлению) — пишите: evgertner@gmail.com, Telegram [@evgertner](https://t.me/evgertner). Для журналистов: [foxaway.app/dlya-smi/](https://foxaway.app/dlya-smi/).
