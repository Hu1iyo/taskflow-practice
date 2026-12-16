#include "analytics.hpp"
#include <cmath>

namespace taskflow {
    SummaryReport build_summary(const std::vector<Task>& tasks) {
        SummaryReport rep;
        rep.total = tasks.size();
        for (const auto& t : tasks) {
            if (t.is_done) rep.done++;
            rep.by_priority[t.priority]++;
        }
        if (rep.total > 0) {
            rep.completion_rate = std::round((static_cast<double>(rep.done) / rep.total) * 1000.0) / 10.0;
        }
        return rep;
    }
}
