# 2. Тензоры и autograd

Тензор — многомерный массив PyTorch. Он имеет форму (`shape`), тип (`dtype`) и устройство (`device`, CPU или GPU). Модель и данные должны находиться на совместимом устройстве.

`requires_grad=True` просит PyTorch отслеживать операции. Вызов `loss.backward()` вычисляет градиенты; оптимизатор обновляет параметры. Перед очередным шагом обучения обычно очищают старые градиенты через `optimizer.zero_grad()`.

```python
import torch
x = torch.tensor([1.0, 2.0], requires_grad=True)
loss = (x ** 2).sum()
loss.backward()
print(x.grad)  # tensor([2., 4.])
```

Сопоставления с NumPy собраны в [`pytorch-for-numpy-users.md`](../pytorch-for-numpy-users.md).

## Самопроверка
1. Как посмотреть форму и тип тензора?
2. Что делает `backward()`?
3. Почему градиенты нужно обнулять между шагами оптимизации?
