# Добавлена ветка для реализации паттерна Strategy
# Реализация паттерна Strategy для расчета штрафа
# Реализация паттерна Observer для уведомлений
from abc import ABC, abstractmethod

# ---------- Strategy: расчёт штрафа за просрочку ----------
class FineStrategy(ABC):
    @abstractmethod
    def calculate(self, overdue_days):
        pass


# Стратегия 1: фиксированный штраф за каждый день просрочки
class FixedFineStrategy(FineStrategy):
    def __init__(self, daily_rate=50):
        self.daily_rate = daily_rate

    def calculate(self, overdue_days):
        return overdue_days * self.daily_rate

# Стратегия 2: прогрессивный штраф (растёт с каждым днём)
class ProgressiveFineStrategy(FineStrategy):
    def calculate(self, overdue_days):
        return sum(day * 10 for day in range(1, overdue_days + 1))

# Контекст для стратегии
class FineContext:
    def __init__(self, strategy: FineStrategy):
        self.strategy = strategy

    def calculate_fine(self, overdue_days):
        return self.strategy.calculate(overdue_days)

# ---------- Observer: уведомление читателя ----------
class ReaderObserver(ABC):
    @abstractmethod
    def update(self, message):
        pass

class EmailReader(ReaderObserver):
    def __init__(self, name):
        self.name = name

    def update(self, message):
        print(f"[Email для {self.name}]: {message}")

class SMSReader(ReaderObserver):
    def __init__(self, name):
        self.name = name

    def update(self, message):
        print(f"[SMS для {self.name}]: {message}")

# Издатель - библиотечный сервис
class LibraryService:
    def __init__(self):
        self.subscribers = []

    def subscribe(self, observer: ReaderObserver):
        self.subscribers.append(observer)

    def unsubscribe(self, observer: ReaderObserver):
        if observer in self.subscribers:
            self.subscribers.remove(observer)

    def notify(self, message):
        for subscriber in self.subscribers:
            subscriber.update(message)

    # Уведомление о приближении срока возврата
    def remind_about_deadline(self, days_left):
        if days_left <= 2:
            self.notify(f"Напоминание: до возврата книги осталось {days_left} дн.")

# ---------- Демонстрация ----------
if __name__ == "__main__":
    # Сценарий 1: расчёт штрафа разными стратегиями
    print("=== Расчёт штрафа за просрочку ===")
    overdue = int(input("Введите количество дней просрочки: "))

    fine_context = FineContext(FixedFineStrategy())
    print(f"Фиксированный штраф: {fine_context.calculate_fine(overdue)} тенге")

    fine_context.strategy = ProgressiveFineStrategy()
    print(f"Прогрессивный штраф: {fine_context.calculate_fine(overdue)} тенге")

    # Сценарий 2: уведомление читателей о приближении срока возврата
    print("\n=== Уведомления о сроке возврата ===")
    library = LibraryService()

    reader1 = EmailReader("Иванов И.И.")
    reader2 = SMSReader("Петров П.П.")

    library.subscribe(reader1)
    library.subscribe(reader2)

    # Срок ещё далёк — уведомлений нет
    library.remind_about_deadline(5)

    # Срок приближается — уведомляются оба читателя
    library.remind_about_deadline(2)

    # Читатель отписался — больше уведомлений не получает
    library.unsubscribe(reader2)
    print("--- Петров П.П. отписан от уведомлений ---")
    library.remind_about_deadline(1)
