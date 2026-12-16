#pragma once
#include <vector>
#include <map>
#include "models.hpp"

namespace taskflow {
    struct SummaryReport {
        size_t total = 0;
        size_t done = 0;
        double completion_rate = 0.0;
        std::map<int, int> by_priority;
    };

    SummaryReport build_summary(const std::vector<Task>& tasks);
}
