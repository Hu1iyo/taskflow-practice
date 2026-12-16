from taskflow.config import get_banner, is_valid_priority

if __name__ == "__main__":
    print(get_banner())
    print("Проверка приоритета 3:", is_valid_priority(3))
