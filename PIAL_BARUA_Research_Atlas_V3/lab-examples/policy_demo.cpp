// Optional independent C++17 learning sample. NOT used by the static website.
// g++ -std=c++17 -O2 lab-examples/policy_demo.cpp -o policy_demo && ./policy_demo
// Prints a simple synthetic score; NOT a published research scheduling algorithm.
#include <iostream>
#include <algorithm>
#include <stdexcept>
#include <iomanip>
struct Region { double carbon; double deadlineSlack; };
double score(const Region& r) {
    if (r.carbon < 0 || r.deadlineSlack < 0 || r.deadlineSlack > 1)
        throw std::invalid_argument("Invalid synthetic input");
    const double clean = 1.0 - std::min(r.carbon / 800.0, 1.0);
    return 0.65 * clean + 0.35 * r.deadlineSlack;
}
int main() {
    std::cout << "Illustrative C++ score: " << std::fixed
              << std::setprecision(3) << score({240, 0.7}) << '\n';
}
