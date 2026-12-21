# Angel Detailing · BMW iDrive 7

В каталоге для iDrive 7 доступны 20 приложений и 7 утилит, включая дополнение для Яндекс Карт. Подключение в MGU Store: `angel-detailing/idrive7-ru`, ветка `main`.

- Основные приложения: [idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps/tree/193b82f7ed9da5471ec991b16fca82367e3930f5), с русскими подписями, графитовыми панелями и единым набором иконок. Приложения IterioDev и Doom исключены.
- Карты на приборной панели: [idrive-apps](https://github.com/robertnisipeanu/idrive-apps), версия 0.10.1 с русской локализацией, которую приложение выбирает по языку iDrive. В этом же источнике доступны служба `waze-on-cluster` 0.18.6 и рендерер `cluster-render` 0.10.0. Соответствующие исходники и лицензии опубликованы автором: [служба карт](https://github.com/robertnisipeanu/idrive-apps/tree/waze-on-cluster%400.18.6), [рендерер](https://github.com/robertnisipeanu/idrive-apps/tree/cluster-render%400.10.0).
- Системный монитор: [hexlay/idrive7-system-monitor](https://github.com/hexlay/idrive7-system-monitor), локальная версия 1.0.10 на базе 1.0.9 с обновлённым оформлением. Лицензии в `licenses/sys_monitor/`.

MGU Store собирает приложения на головном устройстве. Локальный предпросмотр Python-приложений: `python3 kit/tools/build.py --language ru --preview-only`. Предпросмотр не создаёт установочные пакеты.

## Дополнения

- **Темы приборной панели** и **Виджеты проекционного дисплея** от [bimmer-lab](https://github.com/bimmer-lab/apps). Первое меняет оформление всей приборки, второе выводит передачу, подсказки переключения и другие показания на штатный HUD.
- **Центр приборной панели** от [eroobeeroo](https://github.com/eroobeeroo/idrive7-cluster-info). Добавляет показатели в центральную область штатной приборки. Для всех трёх приложений нужен `cluster-render` из этого же каталога или совместимая версия из `robertnisipeanu/idrive-apps`.

- [SpeedCAM](https://github.com/skalitov-bit/bmwcaminfo), версия **0.9.142**. Каталог скачивает оригинальный пакет автора и проверяет его SHA-256. Голосовой компонент `bmwcaminfo-voice` 0.1.63 и служба приборной панели `speedcam-cluster` 0.1.2 доступны в этом же каталоге. Для загрузки нужен доступ к GitHub Releases. Русский язык и голос выбираются в приложении.
- [Яндекс Навигатор на приборной панели (CEBEP)](https://github.com/CEBEP-SPB/MGUAPPS), версия **0.6.0**. Для обычной установки с `waze-on-cluster` 0.15.0 или новее утилита не нужна: служба центрирует положение стрелки сама.

## Проверка обновлений

Для сборки и установки оставьте подключённым системный источник [MGU Store](https://github.com/robertnisipeanu/mgu-store). Для всего набора требуются `mgu-python` от 1.0.2, `mgu-deploy` от 0.8.35 и `mgu-uplink` от 0.7.11. Службы карт и SpeedCAM сверены с [каталогом Карт](https://github.com/robertnisipeanu/idrive-apps/releases/tag/catalog) и [каталогом SpeedCAM](https://github.com/skalitov-bit/bmwcaminfo/releases/tag/catalog).

Проверки на компьютере охватывают сборку предпросмотра, переводы и зависимости. Совместимость с конкретной прошивкой автомобиля требует отдельной проверки. Карты предназначены для приборной панели и HUD.
