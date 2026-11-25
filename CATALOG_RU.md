# Angel Detailing · BMW iDrive 7

Каталог исходников с 16 приложениями для iDrive 7. Подключение в MGU Store: `angel-detailing/idrive7-ru`, ветка `main`.

- Основные приложения: [idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps/tree/ece7399), с правками русских подписей и терминологии. Приложения IterioDev и Doom исключены.
- Карты на приборной панели: [idrive-apps](https://github.com/robertnisipeanu/idrive-apps), версия 0.6.17 с оригинальной русской локализацией, которую приложение выбирает по языку iDrive. Для установки в Store также подключите `robertnisipeanu/idrive-apps` с каналом «Релизы». Оттуда загружаются `waze-on-cluster` 0.14.16 или новее и его зависимость `cluster-render`.
- Системный монитор: [hexlay/idrive7-system-monitor](https://github.com/hexlay/idrive7-system-monitor), версия 1.0.9. Русские название и описание. Лицензии в `licenses/sys_monitor/`.

MGU Store собирает приложения на головном устройстве. Локальный предпросмотр Python-приложений: `python3 kit/tools/build.py --language ru --preview-only`. Предпросмотр не создаёт установочные пакеты.
