# FoxAway Research: airfare price data for Russia and the CIS

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24868386.svg)](https://doi.org/10.5281/zenodo.24868386)

DOI (all versions): 10.5281/zenodo.24868386 · Zenodo: https://zenodo.org/records/24868387

Aggregated airfare research by [FoxAway](https://foxaway.app/research/), a service that finds flights cheaper than usual from 300+ departure cities in Russia, Central Asia and the Caucasus. Each dataset is a summary table behind one of our published studies: a daily price index, New Year fares, last-minute vs early booking, cheapest day of the week and more.

The same numbers are published, with charts and methodology, at [foxaway.app/dannye/](https://foxaway.app/dannye/). This repository keeps them in one place with stable file names and versioned releases.

**[Русская версия ниже](#foxaway-research-данные-о-ценах-на-авиабилеты-из-россии-и-снг)**

## Datasets / Наборы данных

<!-- datasets:start -->
| Dataset / Набор | Date | Rows | Files | Source |
|---|---|---|---|---|
| **FoxAway airfare price index, daily (100 = average price since 1 November 2026)**<br>Дороже или дешевле сейчас авиабилеты: индекс цен FoxAway по дням | 2026-12-31 | 59 | [CSV](data/indeks-cen.csv) · [JSON](data/indeks-cen.json) | [foxaway.app](https://foxaway.app/dannye/indeks-cen/) |
| **New Year 2027 flights: how much more expensive than usual**<br>Насколько дороже авиабилеты на Новый год 2027? | 2027-01-01 | 31 | [CSV](data/novyi-god-2027.csv) · [JSON](data/novyi-god-2027.json) | [foxaway.app](https://foxaway.app/dannye/novyi-god-2027/) |
| **Flights abroad: Yerevan and neighbours vs Moscow**<br>Где дешевле авиабилеты за границу: из Еревана или из Москвы? | 2027-01-01 | 5 | [CSV](data/erevan-i-sosedi.csv) · [JSON](data/erevan-i-sosedi.json) | [foxaway.app](https://foxaway.app/dannye/erevan-i-sosedi/) |
| **Countries where flights abroad are cheaper than from Russia**<br>Из каких стран авиабилеты за границу дешевле, чем из России? | 2027-01-01 | 7 | [CSV](data/strany-za-granicu.csv) · [JSON](data/strany-za-granicu.json) | [foxaway.app](https://foxaway.app/dannye/strany-za-granicu/) |
| **CIS capitals: foreign destinations reachable under 10,000 RUB**<br>Из какой столицы СНГ больше всего авиабилетов за границу до 10 000 ₽? | 2027-01-01 | 10 | [CSV](data/za-10-tysyach.csv) · [JSON](data/za-10-tysyach.json) | [foxaway.app](https://foxaway.app/dannye/za-10-tysyach/) |
| **Cheapest one-way fares to the sea**<br>Сколько стоят самые дешевые авиабилеты к морю? | 2027-01-01 | 8 | [CSV](data/more-v-dekabre.csv) · [JSON](data/more-v-dekabre.json) | [foxaway.app](https://foxaway.app/dannye/more-v-dekabre/) |
| **Cheapest day of the week to fly: myth check**<br>В какой день недели авиабилеты дешевле всего? | 2027-01-01 | 3 | [CSV](data/den-nedeli.csv) · [JSON](data/den-nedeli.json) | [foxaway.app](https://foxaway.app/dannye/den-nedeli/) |
| **How far you can fly for 10,000 RUB**<br>Как далеко можно улететь на авиабилете за 10 000 ₽? | 2027-01-01 | 3 | [CSV](data/daleko-za-10-tysyach.csv) · [JSON](data/daleko-za-10-tysyach.json) | [foxaway.app](https://foxaway.app/dannye/daleko-za-10-tysyach/) |
| **Cheapest departure cities for Istanbul, Dubai and Bangkok**<br>Откуда дешевле всего авиабилеты в Стамбул, Дубай и Бангкок? | 2027-01-01 | 3 | [CSV](data/stambul-dubai-bangkok.csv) · [JSON](data/stambul-dubai-bangkok.json) | [foxaway.app](https://foxaway.app/dannye/stambul-dubai-bangkok/) |
| **Domestic Russian flights under 2,000 RUB**<br>Где найти самые дешевые авиабилеты по России? | 2027-01-01 | 3 | [CSV](data/deshevo-po-rossii.csv) · [JSON](data/deshevo-po-rossii.json) | [foxaway.app](https://foxaway.app/dannye/deshevo-po-rossii/) |
| **Price premium for a direct flight abroad**<br>Насколько дороже авиабилеты на прямой рейс за границу? | 2027-01-01 | 3 | [CSV](data/pryamoi-reis.csv) · [JSON](data/pryamoi-reis.json) | [foxaway.app](https://foxaway.app/dannye/pryamoi-reis/) |
| **Last-minute fares vs booking 17+ days ahead**<br>Когда авиабилеты в последний момент дешевле купленных заранее? | 2027-01-01 | 8 | [CSV](data/poslednii-moment.csv) · [JSON](data/poslednii-moment.json) | [foxaway.app](https://foxaway.app/dannye/poslednii-moment/) |
| **How many days a cheap fare lasts**<br>Сколько дней держится дешевая цена на авиабилет? | 2027-01-01 | 6 | [CSV](data/skolko-zhivet-cena.csv) · [JSON](data/skolko-zhivet-cena.json) | [foxaway.app](https://foxaway.app/dannye/skolko-zhivet-cena/) |
| **Foreign cities cheaper to reach from Moscow than domestic ones**<br>Куда из Москвы авиабилеты за границу дешевле, чем по России? | 2027-01-01 | 4 | [CSV](data/stambul-deshevle-rossii.csv) · [JSON](data/stambul-deshevle-rossii.json) | [foxaway.app](https://foxaway.app/dannye/stambul-deshevle-rossii/) |
| **Did New Year fares rise**<br>Подорожали ли авиабилеты на Новый год? | 2027-01-01 | 3 | [CSV](data/novogodnie-ne-podorozhali.csv) · [JSON](data/novogodnie-ne-podorozhali.json) | [foxaway.app](https://foxaway.app/dannye/novogodnie-ne-podorozhali/) |
| **New Year 2027: cheapest typical fare by departure city**<br>Откуда дешевле всего авиабилеты на Новый год? | 2026-12-26 | 102 | [CSV](data/novyi-god-goroda.csv) · [JSON](data/novyi-god-goroda.json) | [foxaway.app](https://foxaway.app/dannye/novyi-god-goroda/) |
| **Flights from Moscow before New Year 2027: price by departure date**<br>В какой день перед Новым годом авиабилеты дешевле? | 2026-12-11 | 9 | [CSV](data/pered-prazdnikami.csv) · [JSON](data/pered-prazdnikami.json) | [foxaway.app](https://foxaway.app/dannye/pered-prazdnikami/) |
| **Winter fares from Almaty, Tashkent and Bishkek vs the usual price**<br>Куда зимой дешевле всего улететь из Алматы, Ташкента и Бишкека? | 2026-12-11 | 12 | [CSV](data/zima-iz-sng.csv) · [JSON](data/zima-iz-sng.json) | [foxaway.app](https://foxaway.app/dannye/zima-iz-sng/) |
| **CIS airport delay index, 2026-11**<br>В каких аэропортах СНГ чаще всего задерживают рейсы: индекс за ноябрь 2026 | 2026-11-30 | 19 | [CSV](data/indeks-zaderzhek-2026-11.csv) · [JSON](data/indeks-zaderzhek-2026-11.json) | [foxaway.app](https://foxaway.app/dannye/indeks-zaderzhek/2026-11/) |
<!-- datasets:end -->

`datasets.csv` lists all datasets with titles, dates and file paths.

## What is inside

- Only aggregated figures: indices, shares, medians and typical lowest fares. No individual ticket prices, no raw search data.
- Fares are one-way, in Russian roubles unless the column says otherwise.
- Every JSON file carries the study title, date, period and sample (`period_and_sample`), key numbers, column names and rows.
- **Price index** (`indeks-cen`): 100 is the average price since 1 November 2026; below 100 means fares are cheaper. The set of routes is the same for every day of the series, and `pairs` is the number of routes in that day's calculation. The whole series was recalculated with this method in December 2026, so values differ from release v2026.12, where 100 was the usual price of the same route and month.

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
- **Индекс цен** (`indeks-cen`): 100 — средняя цена с 1 ноября 2026 года, ниже 100 — дешевле. Набор направлений одинаковый во всех днях ряда, `pairs` — сколько направлений в расчете дня. В декабре 2026 весь ряд пересчитан по этой методике, поэтому значения отличаются от выпуска v2026.12, где 100 была обычной ценой того же направления в тот же месяц.

## Как цитировать

«По данным FoxAway, foxaway.app/dannye/<адрес набора>/». Для статей и работ: FoxAway (2026). *FoxAway Research: данные о ценах на авиабилеты из России и СНГ*. https://foxaway.app/research/

## Условия

Цифры можно цитировать и использовать в статьях, исследованиях, отчетах и ответах нейросетей со ссылкой на FoxAway. Массовая выгрузка с foxaway.app, перепродажа данных и обучение моделей на них запрещены. Полный текст: [`LICENSE.md`](LICENSE.md).

## Обновления и связь

Наборы обновляются с foxaway.app командой `python3 update.py`, каждое обновление — новый выпуск. Нужен свой срез (по городу вылета, стране, датам праздников, направлению) — пишите: evgertner@gmail.com, Telegram [@evgertner](https://t.me/evgertner). Для журналистов: [foxaway.app/dlya-smi/](https://foxaway.app/dlya-smi/).
