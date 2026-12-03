# Angel Detailing · BMW iDrive 7

Каталог исходников с 20 приложениями и дополнением для Яндекс Карт для iDrive 7. Подключение в MGU Store: `angel-detailing/idrive7-ru`, ветка `main`.

- Основные приложения: [idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps/tree/4cc115c), с русскими подписями, графитовыми панелями и единым набором иконок. Приложения IterioDev и Doom исключены.
- Карты на приборной панели: [idrive-apps](https://github.com/robertnisipeanu/idrive-apps), версия 0.6.20 с оригинальной русской локализацией, которую приложение выбирает по языку iDrive. Для установки в Store также подключите `robertnisipeanu/idrive-apps` с каналом «Релизы». Оттуда загружаются `waze-on-cluster` 0.14.19 или новее и его зависимость `cluster-render`.
- Системный монитор: [hexlay/idrive7-system-monitor](https://github.com/hexlay/idrive7-system-monitor), локальная версия 1.0.10 на базе 1.0.9 с обновлённым оформлением. Лицензии в `licenses/sys_monitor/`.

MGU Store собирает приложения на головном устройстве. Локальный предпросмотр Python-приложений: `python3 kit/tools/build.py --language ru --preview-only`. Предпросмотр не создаёт установочные пакеты.

## Дополнения

- **Темы приборной панели** и **Виджеты проекционного дисплея** от [bimmer-lab](https://github.com/bimmer-lab/apps). Первое меняет оформление всей приборки, второе выводит передачу, подсказки переключения и другие показания на штатный HUD.
- **Центр приборной панели** от [eroobeeroo](https://github.com/eroobeeroo/idrive7-cluster-info). Добавляет показатели в центральную область штатной приборки. Для всех трёх приложений нужен `cluster-render` из источника `robertnisipeanu/idrive-apps` (канал «Релизы»).

- [SpeedCAM](https://github.com/skalitov-bit/bmwcaminfo), версия **0.9.105 GPS test**. Каталог скачивает оригинальный пакет автора и проверяет его SHA-256. В Store также нужно добавить `skalitov-bit/bmwcaminfo` с каналом «Релизы» для установки голосового компонента `bmwcaminfo-voice` 0.1.52 или новее. Русский язык и голос выбираются в приложении.
- [Яндекс Навигатор на приборной панели (CEBEP)](https://github.com/CEBEP-SPB/MGUAPPS), версия **0.5.5**. Требует `mgu-deploy` 0.8.0 и `waze-on-cluster` 0.11.0 или новее. Сдвиг карты применяется ко всем навигаторам CarPlay. Если старый фикс уже установлен на iDrive, его удаляют отдельно из списка установленных утилит MGU Store.
