"""
Главный файл запуска банковской демонстрации.
"""

from exceptions_module import (
    block_account,
    calculate_commission,
    calculate_interest,
    check_balance,
    close_account,
    convert_currency,
    deposit_money,
    open_account,
    process_payment,
    transfer_money,
    validate_age,
    withdraw_money,
)


def run_all_operations() -> None:
    """
    Шаг 9.
    Последовательно вызывает все функции.
    Все исключения должны быть обработаны.
    """
    print("=" * 50)
    print("        ДЕМОНСТРАЦИЯ РАБОТЫ ИСКЛЮЧЕНИЙ")
    print("=" * 50)

    try:
        validate_age(20)
        balance: float = deposit_money(1000, 500)

        balance = withdraw_money(balance, 300)
        balance = transfer_money(balance, 200)

        balance = calculate_interest(balance, 5)
        balance = convert_currency(balance, 1.1)

        commission: float = calculate_commission(balance)
        print(f"Комиссия банка: {commission:.2f}\n")

        balance = process_payment(balance, 100)

        open_account(17)

        try:
            block_account(balance)
        except RuntimeError as error:
            print(f"[Блокировка]: {error}")

        check_balance(balance)

        print(f"Итоговый баланс: {balance:.2f}")

        try:
            close_account(balance)
        except ValueError as error:
            print(f"[Закрытие счёта]: {error}")

    except Exception as error:
        print(f"[Глобальная ошибка]: {error}")

    print("\nРабота программы завершена корректно.")


if __name__ == "__main__":
    run_all_operations()
