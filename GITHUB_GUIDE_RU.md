# Публикация ЛР № 3 на GitHub (Windows)

Рекомендуемое имя репозитория: `lab3-guess-number`.

## 1. Подготовка

1. Установите Python 3.10 или новее с https://www.python.org/downloads/windows/.
2. При установке Python отметьте `Add Python to PATH`.
3. Установите Git с https://git-scm.com/install/windows/.
4. Закройте и заново откройте PowerShell.
5. Проверьте:

```powershell
py --version
git --version
```

Tkinter входит в стандартную библиотеку Python для обычной Windows-установки. Внешние пакеты устанавливать не нужно.

## 2. Проверьте запуск

Распакуйте архив и откройте PowerShell в папке `LR3_Guess_Number`, где лежит `main.py`.

```powershell
py main.py
```

Проверьте новую игру, подсказки «больше» и «меньше», сообщение о победе, меню и настройку размеров окна.

## 3. Создайте репозиторий на GitHub

1. Откройте https://github.com/ и войдите в аккаунт `palesiemens`.
2. Нажмите `+` → `New repository`.
3. Укажите имя `lab3-guess-number`.
4. Выберите `Public`.
5. Не добавляйте README и `.gitignore` на сайте: они есть в архиве.
6. Нажмите `Create repository` и скопируйте HTTPS URL.

## 4. Загрузите проект

Откройте PowerShell в распакованной папке, например:

```powershell
cd C:\Study\LR3_Guess_Number
```

Выполните:

```powershell
git init -b main
git config user.name "Богданов Даниил Алексеевич"
git config user.email "АДРЕС_ПОЧТЫ_ИЗ_GITHUB"
git add .
git status
git commit -m "Лабораторная работа № 3: игра Угадай число"
```

Подключите репозиторий и отправьте файлы:

```powershell
git remote add origin https://github.com/palesiemens/lab3-guess-number.git
git remote -v
git push -u origin main
```

Если имя репозитория отличается, используйте URL, который показывает GitHub.

## 5. Как должен выглядеть репозиторий

```text
lab3-guess-number/
├── docs/
│   ├── ЛР3_Отчет_Вариант_4.docx
│   ├── ЛР3_Отчет_Вариант_4.pdf
│   └── defense_questions.md
├── prototypes/
│   ├── main_window_prototype.png
│   └── window_settings_prototype.png
├── .gitignore
├── GITHUB_GUIDE_RU.md
├── README.md
├── game.py
└── main.py
```

## 6. Проверка

Откройте репозиторий на GitHub и убедитесь, что он Public, README отображается, а все папки и файлы открываются без авторизации. После `git push` команда `git status` должна показывать чистое рабочее дерево.

## 7. Ссылка в отчёте

После создания репозитория откройте DOCX и в подразделе 3.8 замените текст-заполнитель на фактический URL:

`https://github.com/palesiemens/lab3-guess-number`

Сохраните DOCX, экспортируйте PDF и замените оба файла в `docs`. Затем отправьте изменения:

```powershell
git add docs
git commit -m "Добавлена ссылка на GitHub в отчет"
git push
```
