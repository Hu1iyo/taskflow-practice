#include "config.hpp"

namespace taskflow {
    std::string get_banner() {
        return APP_NAME + " v" + VERSION + " — Модульный трекер задач";
    }

    bool is_valid_priority(int level) {
        for (const auto& pair : PRIORITY_LEVELS) {
            if (pair.second == level) {
                return true;
            }
        }
        return false;
    }
}
