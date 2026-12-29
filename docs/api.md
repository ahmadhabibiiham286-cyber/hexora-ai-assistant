# API Python

## HexoraChatbot

```python
from hexora.core.chatbot import HexoraChatbot

bot = HexoraChatbot()
answer = bot.respond("hitung 10 + 5")
```

## Calculator

```python
from features.calculator import Calculator

value = Calculator().evaluate("12 * 3")
```

## Memory

```python
from hexora.core.memory import Memory

memory = Memory(persist=False)
memory.remember("halo", "hai")
```

## TodoStore

```python
from features.todo import TodoStore

store = TodoStore()
store.add("Tulis dokumentasi")
```
