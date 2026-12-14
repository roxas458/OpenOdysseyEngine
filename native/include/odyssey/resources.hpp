// SPDX-License-Identifier: GPL-3.0-only
#pragma once
#include <cstddef>
#include <filesystem>
#include <string>
namespace odyssey {
struct ResourceSummary {
    std::size_t entries{};
    std::size_t auxiliary{};
    std::string firstText;
};
// Inspect trusted local game resources using the pinned reone readers.
ResourceSummary inspect(const std::string& format, const std::filesystem::path& path);
}
