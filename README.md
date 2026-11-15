# cache-project
Caching application on two VMs: Go, PostgreSQL, Flask and Redis. DEB/RPM packaging and firewall rules.


Тестовый стенд на двух виртуальных машинах. Backend на Go получает данные из PostgreSQL. Прокси на Flask кеширует ответы в Redis с TTL 60 секунд.

## Архитектура
Стенд развёрнут в Parallels Desktop. Архитектура обеих ВМ — ARM64.

- **Backend:** Ubuntu — Go Backend API, PostgreSQL 18.
- **Proxy:** CentOS Stream 9 — Flask Proxy API, Redis 7+.

Путь запроса:

Клиент → Flask Proxy → Redis. При отсутствии данных в кеше: Flask Proxy → Go Backend → PostgreSQL.


## Реализация

- Backend упакован в DEB, прокси — в RPM.
- Приложения запущены как systemd-сервисы от отдельных системных пользователей.
- Сетевые ограничения настроены через nftables на Ubuntu и firewalld на CentOS.
- Backend принимает запросы только с ВМ прокси.
- Исходящие соединения backend ограничены доступом к PostgreSQL.
- PostgreSQL и Redis доступны только через loopback.
- Проверены кеширование, ограничения доступа и запуск после перезагрузки.
  

## Состав репозитория

```text
.
├── README.md
├── ubuntu/
│   ├── control
│   └── rules.sh
└── centos/
    ├── cache-api.spec
    └── rules.sh
```
