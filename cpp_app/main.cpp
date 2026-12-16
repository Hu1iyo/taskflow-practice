#include <iostream>
#include "config.hpp"

int main() {
    std::cout << taskflow::get_banner() << std::endl;
    std::cout << "Проверка приоритета 3: " << std::boolalpha << taskflow::is_valid_priority(3) << std::endl;
    return 0;
}
