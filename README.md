# FirstLessonDRF

Учебный API задач на Django REST Framework. Ветка main воспроизводит финальный вариант урока с ModelViewSet и DefaultRouter.

## Запуск на macOS

В каталоге проекта с Python 3.13 или 3.14 выполните

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py test
python manage.py runserver
```

Откройте [админку](http://127.0.0.1:8000/admin/), войдите под созданной учётной записью и перейдите к [списку задач](http://127.0.0.1:8000/) в том же браузере. База изначально пустая. В HTML-форме введите Title и Description, выберите User и нажмите POST.

| Метод | Путь | Действие |
| --- | --- | --- |
| POST | `/accounts/login/` | Войти по username и password с сохранением сессии |
| GET, POST | `/` | Получить список или создать задачу |
| GET, PUT, PATCH, DELETE | `/2/` | Прочитать, заменить, изменить или удалить задачу с ID 2 |
| GET | `/?completed=true` | Показать выполненные задачи |
| GET | `/?id=2` | Отфильтровать список по ID |
| GET | `/?limit=3&offset=3` | Получить следующие три задачи |

## Сверка с записью

- 35:50 и 45:10 — SessionAuthentication, LimitOffsetPagination и три задачи на странице в финале.
- 42:19 — TaskAPIView в tasks/views.py. В search_fields перечислены title и description, но SearchFilter не подключён. Параметр search не фильтрует результаты.
- 45:42 — маршруты в tasks/urls.py. Предыдущие варианты оставлены в комментариях.

Модель, сериализатор, вход и часть старых примеров восстановлены по поведению приложения. Полный исходный код этих файлов в записи не виден. Тесты и инструкция добавлены отдельно. Данные преподавателя не включены. Поле completed можно менять в админке.

Только для локального обучения. Как в финале урока, любой вошедший пользователь видит и может изменять все задачи.
