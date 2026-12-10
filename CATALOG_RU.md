# Angel Detailing · BMW iDrive 7

Каталог исходников с 20 приложениями и дополнением для Яндекс Карт для iDrive 7. Подключение в MGU Store: `angel-detailing/idrive7-ru`, ветка `main`.

- Основные приложения: [idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps/tree/3910df70711834c2ee03a06f5d9c92f1f176cad1), с русскими подписями, графитовыми панелями и единым набором иконок. Приложения IterioDev и Doom исключены.
- Карты на приборной панели: [idrive-apps](https://github.com/robertnisipeanu/idrive-apps), версия 0.7.0 с русской локализацией, которую приложение выбирает по языку iDrive. В этом же источнике доступны служба `waze-on-cluster` 0.15.2 и рендерер `cluster-render` 0.9.4. Соответствующие исходники и лицензии опубликованы автором: [служба карт](https://github.com/robertnisipeanu/idrive-apps/tree/waze-on-cluster%400.15.2), [рендерер](https://github.com/robertnisipeanu/idrive-apps/tree/cluster-render%400.9.4).
- Системный монитор: [hexlay/idrive7-system-monitor](https://github.com/hexlay/idrive7-system-monitor), локальная версия 1.0.10 на базе 1.0.9 с обновлённым оформлением. Лицензии в `licenses/sys_monitor/`.

MGU Store собирает приложения на головном устройстве. Локальный предпросмотр Python-приложений: `python3 kit/tools/build.py --language ru --preview-only`. Предпросмотр не создаёт установочные пакеты.

## Дополнения

- **Темы приборной панели** и **Виджеты проекционного дисплея** от [bimmer-lab](https://github.com/bimmer-lab/apps). Первое меняет оформление всей приборки, второе выводит передачу, подсказки переключения и другие показания на штатный HUD.
- **Центр приборной панели** от [eroobeeroo](https://github.com/eroobeeroo/idrive7-cluster-info). Добавляет показатели в центральную область штатной приборки. Для всех трёх приложений нужен `cluster-render` из источника `robertnisipeanu/idrive-apps` (канал «Релизы»).

- [SpeedCAM](https://github.com/skalitov-bit/bmwcaminfo), версия **0.9.105 GPS test**. Каталог скачивает оригинальный пакет автора и проверяет его SHA-256. Голосовой компонент `bmwcaminfo-voice` 0.1.52 доступен в этом же каталоге и подтягивается при установке SpeedCAM. Русский язык и голос выбираются в приложении.
- [Яндекс Навигатор на приборной панели (CEBEP)](https://github.com/CEBEP-SPB/MGUAPPS), версия **0.6.0**. Для обычной установки с `waze-on-cluster` 0.15.0 или новее утилита не нужна: служба центрирует положение стрелки сама.
