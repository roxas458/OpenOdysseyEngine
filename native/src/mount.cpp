// SPDX-License-Identifier: GPL-3.0-only
#include "odyssey/mount.hpp"
#include "odyssey/resources.hpp"
#include "reone/resource/container.h"
#include "reone/resource/gameprobe.h"
#include "reone/resource/odysseyroots.h"
#include "reone/resource/typeutil.h"
#include "reone/system/fileutil.h"
namespace odyssey {
namespace fs = std::filesystem;
using namespace reone::resource;
Installation probeInstallation(const fs::path& root) {
    auto game = GameProbe(root).probe();
    auto roots = defaultOdysseyResourceRoots(root);
    // Opening the KEY/BIF index verifies that referenced archive files are accessible.
    auto index = openKeyBif(reone::getFileIgnoreCase(root, "chitin.key"));
    (void)index;
    auto tlk = reone::findFileIgnoreCase(root, "dialog.tlk");
    bool dialog = tlk && fs::is_regular_file(*tlk);
    if (dialog) {
        auto summary = odyssey::inspect("tlk", *tlk);
        dialog = summary.entries > 0;
    }
    return {game == GameID::KotOR ? "KOTOR" : "TSL", dialog,
            discoverModuleRoots(primaryModuleSearchRoots(game, root, roots))};
}

MountedData resolveResource(const fs::path& root, const std::string& module,
                            const std::string& resref, const std::string& extension) {
    if (!reone::isValidResRef(resref))
        throw std::invalid_argument("Invalid resource name");
    auto type = getResTypeByExt(boost::to_lower_copy(extension), false);
    if (type == ResType::Invalid) throw std::invalid_argument("Unknown resource type");
    ResourceId id(boost::to_lower_copy(resref), type);
    auto game = GameProbe(root).probe();
    auto roots = defaultOdysseyResourceRoots(root);
    using Container = std::unique_ptr<IResourceContainer>;
    std::vector<std::pair<std::string, Container>> sources;
    auto overrides = looseOverrideRoots(game, root, roots);
    for (auto it = overrides.rbegin(); it != overrides.rend(); ++it)
        sources.emplace_back("override", openFolder(*it));
    // Diagnostic view only: loose override, selected module archives, base KEY/BIF.
    // The full engine retains its own runtime module and saved-state policy.
    if (!module.empty() && module != "-") {
        if (!reone::isValidResRef(module))
            throw std::invalid_argument("Invalid module name");
        auto found = discoverModuleSources(module, primaryModuleSearchRoots(game, root, roots));
        auto primary = selectModulePrimary({game, module, false, false}, plannerInventory(found));
        if (!primary) throw std::runtime_error("Module not found");
        auto add = [&](const DiscoveredModuleSource& s) {
            auto ext = boost::to_lower_copy(s.path.extension().string());
            if (ext == ".rim") sources.emplace_back(s.filename, openRim(s.path));
            else if (ext == ".mod" || ext == ".erf" || ext == ".hak")
                sources.emplace_back(s.filename, openErf(s.path));
            else throw std::runtime_error("Unsupported module archive in diagnostic view");
        };
        bool mounted = false;
        for (const auto& source : found.sources) {
            if (source.candidate.sourceId == primary->candidate.source.sourceId) {
                add(source); mounted = true; break;
            }
        }
        if (!mounted) throw std::runtime_error("Selected module source missing");
        for (const auto& source : found.sources) {
            if (source.candidate.family == ModuleArchiveFamily::StaticRim)
                add(source);
        }
    }
    sources.emplace_back("keybif", openKeyBif(reone::getFileIgnoreCase(root, "chitin.key")));
    for (const auto& source : sources)
        if (auto bytes = source.second->findResourceData(id))
            return {source.first, std::move(*bytes)};
    throw std::runtime_error("Resource not found");
}

void writeResource(const fs::path& output, const MountedData& data) {
    if (fs::exists(output) || fs::is_symlink(output))
        throw std::runtime_error("Refusing to overwrite an existing output");
    std::ofstream stream(output, std::ios::binary);
    if (!stream) throw std::runtime_error("Cannot open output");
    if (!data.bytes.empty())
        stream.write(data.bytes.data(), static_cast<std::streamsize>(data.bytes.size()));
    stream.close();
    if (!stream) throw std::runtime_error("Cannot write output");
}
}
