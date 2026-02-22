"""
Модуль демонстрирует работу исключений в Python
на примере упрощённой банковской системы.
"""

# ШАГ 6. Пользовательские исключения


class InvalidAgeError(Exception):
    """Исключение: недопустимый возраст клиента."""


class InsufficientFundsError(Exception):
    """Исключение: недостаточно средств на счёте."""


class NegativeAmountError(Exception):
    """Исключение: отрицательная сумма операции."""


# ШАГ 1. Функции без обработки исключений


def validate_age(age: int) -> bool:
    """
    Шаг 1.
    Проверяет возраст клиента.
    Выбрасывает исключение при недопустимом возрасте.
    Обработчиков внутри НЕТ.
    """
    if age < 18:
        raise ValueError("Клиент должен быть старше 18 лет")
    return True


def deposit_money(balance: float, amount: float) -> float:
    """
    Шаг 1.
    Пополнение счёта.
    Выбрасывает исключение при отрицательной сумме.
    Обработчиков внутри НЕТ.
    """
    if amount <= 0:
        raise ValueError("Сумма пополнения должна быть положительной")
    return balance + amount


# ШАГ 2. Один обработчик Exception, без finally


def withdraw_money(balance: float, amount: float) -> float:
    """
    Шаг 2.
    Снятие средств.
    Содержит один обработчик общего типа Exception.
    """
    try:
        if amount <= 0:
            raise ValueError("Сумма должна быть положительной")

        if amount > balance:
            raise RuntimeError("Недостаточно средств")

        return balance - amount

    except Exception as error:
        print(f"[Ошибка при снятии]: {error}")
        print("Операция отменена.")
        return balance


# ШАГ 3. Один обработчик + finally


def transfer_money(balance: float, amount: float) -> float:
    """
    Шаг 3.
    Перевод средств.
    Содержит один обработчик Exception и блок finally.
    """
    try:
        if amount <= 0:
            raise ValueError("Сумма перевода должна быть положительной")

        if amount > balance:
            raise RuntimeError("Недостаточно средств для перевода")

        balance -= amount
        print("Перевод выполнен успешно.")
        return balance

    except Exception as error:
        print(f"[Ошибка перевода]: {error}")
        return balance

    finally:
        print("Завершение операции перевода.\n")


# ШАГ 4. Несколько обработчиков разных типов


def calculate_interest(balance: float, rate: float) -> float:
    """
    Шаг 4.
    Начисление процентов.
    Используются разные типы исключений.
    """
    try:
        if rate < 0:
            raise ValueError("Процентная ставка не может быть отрицательной")

        return balance * (1 + rate / 100)

    except ValueError as error:
        print(f"[Ошибка значения]: {error}")
        return balance

    except TypeError as error:
        print(f"[Ошибка типа данных]: {error}")
        return balance

    except Exception as error:
        print(f"[Неизвестная ошибка]: {error}")
        return balance

    finally:
        print("Расчёт процентов завершён.\n")


def convert_currency(amount: float, rate: float) -> float:
    """
    Шаг 4.
    Конвертация валюты.
    """
    try:
        if rate == 0:
            raise ZeroDivisionError("Курс не может быть равен нулю")

        return amount * rate

    except ZeroDivisionError as error:
        print(f"[Ошибка деления]: {error}")
        return amount

    except TypeError as error:
        print(f"[Ошибка типа]: {error}")
        return amount

    except Exception as error:
        print(f"[Прочая ошибка]: {error}")
        return amount


def calculate_commission(amount: float) -> float:
    """
    Шаг 4.
    Расчёт комиссии.
    """
    try:
        if amount < 0:
            raise ValueError("Сумма не может быть отрицательной")

        return amount * 0.05

    except ValueError as error:
        print(f"[Ошибка комиссии]: {error}")
        return 0

    except TypeError as error:
        print(f"[Ошибка типа]: {error}")
        return 0

    except Exception as error:
        print(f"[Неожиданная ошибка]: {error}")
        return 0


# ШАГ 5. Генерация и обработка ВСЕХ исключений внутри функции


def process_payment(balance: float, amount: float) -> float:
    """
    Шаг 5.
    Генерирует исключения и обрабатывает их внутри себя.
    """
    try:
        if amount < 0:
            raise NegativeAmountError("Отрицательная сумма платежа")

        if amount > balance:
            raise InsufficientFundsError("Недостаточно средств")

        balance -= amount
        print("Платёж успешно выполнен.")
        return balance

    except NegativeAmountError as error:
        print(f"[Ошибка платежа]: {error}")
        return balance

    except InsufficientFundsError as error:
        print(f"[Ошибка платежа]: {error}")
        return balance

    finally:
        print("Операция оплаты завершена.\n")


# ШАГ 7. Использование пользовательского исключения


def open_account(age: int) -> bool:
    """
    Шаг 7.
    Выбрасывает пользовательское исключение InvalidAgeError.
    """
    try:
        if age < 18:
            raise InvalidAgeError(
                "Невозможно открыть счёт несовершеннолетнему"
            )

        print("Счёт успешно открыт.")
        return True

    except InvalidAgeError as error:
        print(f"[Ошибка открытия счёта]: {error}")
        return False


# ШАГ 8. Дополнительные функции


def block_account(balance: float) -> bool:
    """
    Шаг 8.
    Блокирует счёт при отрицательном балансе.
    """
    if balance < 0:
        raise RuntimeError("Счёт заблокирован из-за задолженности")
    return True


def close_account(balance: float) -> bool:
    """
    Шаг 8.
    Закрытие счёта.
    """
    if balance != 0:
        raise ValueError("Невозможно закрыть счёт с ненулевым балансом")
    return True


def check_balance(balance: float) -> float:
    """
    Шаг 8.
    Проверка баланса.
    """
    if balance < 0:
        raise ArithmeticError("Баланс не может быть отрицательным")
    return balance
