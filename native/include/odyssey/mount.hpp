// SPDX-License-Identifier: GPL-3.0-only
#pragma once
#include <filesystem>
#include <string>
#include <vector>
namespace odyssey {
struct MountedData { std::string source; std::vector<char> bytes; };
struct Installation { std::string game; bool dialog; std::vector<std::string> modules; };
Installation probeInstallation(const std::filesystem::path& root);
MountedData resolveResource(const std::filesystem::path& root, const std::string& module,
                            const std::string& resref, const std::string& extension);
void writeResource(const std::filesystem::path& output, const MountedData& data);
}
