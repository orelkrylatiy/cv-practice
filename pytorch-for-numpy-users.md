# PyTorch for NumPy users

> Markdown-версия справочника из репозитория [wkentaro/pytorch-for-numpy-users](https://github.com/wkentaro/pytorch-for-numpy-users). Сохранены сопоставления функций и основные примеры из оригинала. В оригинальном `README.md` таблицы оформлены HTML; здесь они представлены в Markdown.
>
> **Примечание:** это справочник из репозитория, а не гарантия актуальности или полной эквивалентности API современных версий NumPy/PyTorch. Некоторые операции имеют разные ограничения и семантику.

## Types — типы данных

| NumPy | PyTorch |
|---|---|
| `np.ndarray` | `torch.Tensor` |
| `np.float32` | `torch.float32`, `torch.float` |
| `np.float64` | `torch.float64`, `torch.double` |
| `np.float16` | `torch.float16`, `torch.half` |
| `np.int8` | `torch.int8` |
| `np.uint8` | `torch.uint8` |
| `np.int16` | `torch.int16`, `torch.short` |
| `np.int32` | `torch.int32`, `torch.int` |
| `np.int64` | `torch.int64`, `torch.long` |

## Ones and zeros — создание массивов

| NumPy | PyTorch |
|---|---|
| `np.empty((2, 3))` | `torch.empty(2, 3)` |
| `np.empty_like(x)` | `torch.empty_like(x)` |
| `np.eye` | `torch.eye` |
| `np.identity` | `torch.eye` |
| `np.ones` | `torch.ones` |
| `np.ones_like` | `torch.ones_like` |
| `np.zeros` | `torch.zeros` |
| `np.zeros_like` | `torch.zeros_like` |

## From existing data — из существующих данных

| NumPy | PyTorch |
|---|---|
| `np.array([[1, 2], [3, 4]])` | `torch.tensor([[1, 2], [3, 4]])` |
| `np.array([3.2, 4.3], dtype=np.float16)` | `torch.tensor([3.2, 4.3], dtype=torch.float16)` |
| `np.float16([3.2, 4.3])` | `torch.tensor([3.2, 4.3], dtype=torch.float16)` |
| `x.copy()` | `x.clone()` |
| `x.astype(np.float32)` | `x.type(torch.float32)` или `x.float()` |
| `np.fromfile(file)` | `torch.tensor(torch.Storage(file))` (как указано в исходнике; устаревший вариант) |
| `np.frombuffer` | Не указано в источнике |
| `np.fromfunction` | Не указано в источнике |
| `np.fromiter` | Не указано в источнике |
| `np.fromstring` | Не указано в источнике |
| `np.load` | `torch.load` (форматы сериализации различаются) |
| `np.loadtxt` | Не указано в источнике |
| `np.concatenate` | `torch.cat` |

## Numerical ranges — диапазоны чисел

| NumPy | PyTorch |
|---|---|
| `np.arange(10)` | `torch.arange(10)` |
| `np.arange(2, 3, 0.1)` | `torch.arange(2, 3, 0.1)` |
| `np.linspace` | `torch.linspace` |
| `np.logspace` | `torch.logspace` |

## Linear algebra — линейная алгебра

| NumPy | PyTorch |
|---|---|
| `np.dot` | `torch.dot` (1D), `torch.mm` (2D), `torch.mv` (матрица × вектор) |
| `np.matmul` | `torch.matmul` |
| `np.tensordot` | `torch.tensordot` |
| `np.einsum` | `torch.einsum` |

## Building matrices — построение матриц

| NumPy | PyTorch |
|---|---|
| `np.diag` | `torch.diag` |
| `np.tril` | `torch.tril` |
| `np.triu` | `torch.triu` |

## Attributes — атрибуты

| NumPy | PyTorch |
|---|---|
| `x.shape` | `x.shape`, `x.size()` |
| `x.strides` | `x.stride()` |
| `x.ndim` | `x.dim()` |
| `x.data` | `x.data` |
| `x.size` | `x.nelement()` |
| `x.dtype` | `x.dtype` |

## Indexing — индексация

| NumPy | PyTorch |
|---|---|
| `x[0]` | `x[0]` |
| `x[:, 0]` | `x[:, 0]` |
| `x[indices]` | `x[indices]` |
| `np.take(x, indices)` | `torch.take(x, torch.LongTensor(indices))` |
| `x[x != 0]` | `x[x != 0]` |

## Shape manipulation — изменение формы

| NumPy | PyTorch |
|---|---|
| `x.reshape(...)` | `x.reshape(...)`, `x.view(...)` |
| `x.resize(...)` | `x.resize_(...)` (семантика различается) |
| — | `x.resize_as_(...)` |
| `x.transpose(2, 0, 1)` | `x.permute(2, 0, 1)` |
| `x.flatten()` | `x.view(-1)` (при совместимой раскладке в памяти) |
| `x.squeeze()` | `x.squeeze()` |
| `x[:, None]` | `x[:, None]` |
| `np.expand_dims(x, 1)` | `x.unsqueeze(1)` |

Пример перестановки осей из репозитория:

```python
# NumPy
x = np.arange(6).reshape(3, 2, 1)
x.transpose(2, 0, 1)  # 012 -> 201

# PyTorch
x = torch.arange(6).reshape(3, 2, 1)
x.permute(2, 0, 1)
# Альтернатива из оригинала:
x.transpose(1, 2).transpose(0, 1)  # 012 -> 021 -> 201
```

## Item selection and manipulation — выбор и изменение элементов

| NumPy | PyTorch |
|---|---|
| `np.put` | Не указано в источнике |
| `x.put` | `x.put_` |
| `x.repeat(2)` | `x.repeat_interleave(2)` |
| `np.tile(x, (3, 2))` | `x.repeat(3, 2)` |
| `np.choose(idxs, x)` | Индексация или `torch.gather` (пример ниже) |
| `np.sort` | `torch.sort(x, dim=...)` |
| `np.argsort` | `torch.sort(x, dim=...)` (вторая часть результата — индексы) |
| `np.nonzero` | `torch.nonzero` |
| `np.where` | `torch.where` |
| `x[::-1]` | `torch.flip(x, [0])` |
| `np.unique(x)` | `torch.unique(x)` |

Повтор элементов отличается:

```python
# NumPy
x = np.array([1, 2, 3])
x.repeat(2)  # [1, 1, 2, 2, 3, 3]

# PyTorch
x = torch.tensor([1, 2, 3])
x.repeat_interleave(2)  # [1, 1, 2, 2, 3, 3]
x.repeat(2)             # [1, 2, 3, 1, 2, 3]

# Альтернатива из оригинала:
x.repeat(2).reshape(2, -1).transpose(1, 0).reshape(-1)
# [1, 1, 2, 2, 3, 3]
```

Выбор элементов (`np.choose`) из оригинала:

```python
# NumPy
x = np.array([[0, 1], [2, 3], [4, 5]])
idxs = np.array([0, 2])
np.choose(idxs, x)  # [0, 5]

# PyTorch
x = torch.tensor([[0, 1], [2, 3], [4, 5]])
idxs = torch.tensor([0, 2])
x[idxs, torch.arange(x.shape[1])]  # [0, 5]
torch.gather(x, 0, idxs[None, :])[0]  # [0, 5]
```

## Calculation — вычисления и редукции

| NumPy | PyTorch |
|---|---|
| `x.min` | `x.min` |
| `x.argmin` | `x.argmin` |
| `x.max` | `x.max` |
| `x.argmax` | `x.argmax` |
| `x.clip` | `x.clamp` |
| `x.round` | `x.round` |
| `np.floor(x)` | `torch.floor(x)`, `x.floor()` |
| `np.ceil(x)` | `torch.ceil(x)`, `x.ceil()` |
| `x.trace` | `x.trace` |
| `x.sum` | `x.sum` |
| `x.sum(axis=0)` | `x.sum(0)` |
| `x.cumsum` | `x.cumsum` |
| `x.mean` | `x.mean` |
| `x.std` | `x.std` (проверьте параметры коррекции) |
| `x.prod` | `x.prod` |
| `x.cumprod` | `x.cumprod` |
| `x.all` | `x.all` |
| `x.any` | `x.any` |

## Arithmetic and comparison operations — сравнение

| NumPy | PyTorch |
|---|---|
| `np.less` | `x.lt` |
| `np.less_equal` | `x.le` |
| `np.greater` | `x.gt` |
| `np.greater_equal` | `x.ge` |
| `np.equal` | `x.eq` |
| `np.not_equal` | `x.ne` |

## Random numbers — случайные числа

| NumPy | PyTorch |
|---|---|
| `np.random.seed` | `torch.manual_seed` |
| `np.random.permutation(5)` | `torch.randperm(5)` |

## Numerical operations — числовые операции

| NumPy | PyTorch |
|---|---|
| `np.sign` | `torch.sign` |
| `np.sqrt` | `torch.sqrt` |

---

**Источник:** [wkentaro/pytorch-for-numpy-users](https://github.com/wkentaro/pytorch-for-numpy-users) · [оригинальный README.md](https://github.com/wkentaro/pytorch-for-numpy-users/blob/main/README.md) · [лицензия MIT](https://github.com/wkentaro/pytorch-for-numpy-users/blob/main/LICENSE)
