# CV Practice — обучение компьютерному зрению

Учебный репозиторий: короткая теория → практика → мини-проект. Материалы рассчитаны на постепенное изучение Python, PyTorch и основ computer vision.

## Быстрый старт

```bash
python3 -m venv .venv
source .venv/bin/activate          # Windows: .venv\\Scripts\\activate
python -m pip install --upgrade pip
pip install -r requirements.txt
jupyter lab
```

Откройте ноутбук `CV2_02_dense_models.ipynb` или начните с `practice/01_tensors/tensors.py`. Для запуска ноутбука в Jupyter Lab используйте папку репозитория.

> PyTorch CPU устанавливается через общий файл requirements. Если нужен CUDA, выберите команду установки для своей версии CUDA на [официальной странице PyTorch](https://pytorch.org/get-started/locally/).

## Маршрут

1. [План обучения](ROADMAP.md)
2. [Теория](theory/README.md)
3. [Практика](practice/README.md)
4. [Мини-проекты](projects/README.md)

## Правило занятия

Прочитайте тему, запишите определения своими словами, выполните практику, затем измените один параметр/пример и зафиксируйте наблюдение. Не загружайте датасеты и большие модели в Git: для них предусмотрена папка `data/`.
