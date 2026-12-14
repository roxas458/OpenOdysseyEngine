// SPDX-License-Identifier: GPL-3.0-only
#include "odyssey/resources.hpp"
#include <iostream>
#include <stdexcept>
int main(int argc, char** argv) {
    if (argc != 3) {
        std::cerr << "Usage: odyssey-resource <key|bif|rim|erf|gff|tlk> <file>\n";
        return 2;
    }
    try {
        auto summary = odyssey::inspect(argv[1], argv[2]);
        std::cout << summary.entries << " " << summary.auxiliary << "\n" << summary.firstText << "\n";
        return 0;
    } catch (const std::exception& e) {
        std::cerr << e.what() << "\n";
        return 1;
    }
}
