// SPDX-License-Identifier: GPL-3.0-only
#include "odyssey/resources.hpp"
#include "reone/resource/format/keyreader.h"
#include "reone/resource/format/bifreader.h"
#include "reone/resource/format/rimreader.h"
#include "reone/resource/format/erfreader.h"
#include "reone/resource/format/gffreader.h"
#include "reone/resource/format/tlkreader.h"
#include "reone/resource/talktable.h"
#include "reone/system/stream/fileinput.h"
namespace odyssey {
using namespace reone::resource;
ResourceSummary inspect(const std::string& format, const std::filesystem::path& path) {
    if (!std::filesystem::is_regular_file(path) || std::filesystem::file_size(path) < 8)
        throw std::runtime_error("Missing or truncated resource");
    reone::FileInputStream input(path);
    ResourceSummary result;
    if (format == "key") {
        KeyReader reader(input); reader.load();
        result.entries = reader.keys().size(); result.auxiliary = reader.files().size();
    } else if (format == "bif") {
        BifReader reader(input); reader.load(); result.entries = reader.resources().size();
    } else if (format == "rim") {
        RimReader reader(input); reader.load(); result.entries = reader.resources().size();
    } else if (format == "erf") {
        ErfReader reader(input); reader.load();
        result.entries = reader.resources().size(); result.auxiliary = reader.keys().size();
    } else if (format == "gff") {
        GffReader reader(input); reader.load();
        auto root = reader.root();
        if (!root) throw std::runtime_error("GFF root missing");
        result.entries = 1;
        result.firstText = root->getString("Name");
    } else if (format == "tlk") {
        TlkReader reader(input); reader.load();
        auto table = reader.table();
        if (!table) throw std::runtime_error("TLK table missing");
        result.entries = static_cast<std::size_t>(table->getStringCount());
        result.auxiliary = table->languageId();
        if (result.entries) result.firstText = table->getString(0).text;
    } else {
        throw std::invalid_argument("Unsupported resource format");
    }
    return result;
}
}
