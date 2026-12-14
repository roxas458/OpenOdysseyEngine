// SPDX-License-Identifier: GPL-3.0-only
#include "odyssey/mount.hpp"
#include <iostream>
#include <stdexcept>
int main(int argc, char** argv) {
    try {
        if (argc == 3 && std::string(argv[1]) == "probe") {
            auto result = odyssey::probeInstallation(argv[2]);
            std::cout << result.game << "\ndialog=" << (result.dialog ? "ok" : "missing") << "\n";
            for (const auto& module : result.modules) std::cout << "module=" << module << "\n";
            return result.dialog ? 0 : 1;
        }
        if (argc == 7 && std::string(argv[1]) == "extract") {
            auto result = odyssey::resolveResource(argv[2], argv[3], argv[4], argv[5]);
            odyssey::writeResource(argv[6], result);
            std::cout << result.source << " " << result.bytes.size() << "\n";
            return 0;
        }
        std::cerr << "Usage: odyssey-mount probe GAME_DIR\n"
                     "       odyssey-mount extract GAME_DIR MODULE_OR_DASH RESREF EXT OUTPUT\n";
        return 2;
    } catch (const std::exception& e) { std::cerr << e.what() << "\n"; return 1; }
}
