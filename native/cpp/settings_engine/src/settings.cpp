#include "axia/settings.hpp"

#include <algorithm>
#include <cctype>
#include <cerrno>
#include <charconv>
#include <cmath>
#include <cstdlib>
#include <fstream>
#include <sstream>
#include <system_error>

namespace axia::settings {

std::string_view to_string(Level level) {
    switch (level) {
        case Level::Personal: return "personal";
        case Level::Space: return "space";
        case Level::Organization: return "organization";
        case Level::System: return "system";
        case Level::Module: return "module";
    }
    return "module";
}

std::optional<Level> level_from_string(std::string_view text) {
    if (text == "personal") return Level::Personal;
    if (text == "space") return Level::Space;
    if (text == "organization") return Level::Organization;
    if (text == "system") return Level::System;
    if (text == "module") return Level::Module;
    return std::nullopt;
}

std::string_view to_string(ValueType type) {
    switch (type) {
        case ValueType::String: return "string";
        case ValueType::Integer: return "integer";
        case ValueType::Decimal: return "decimal";
        case ValueType::Boolean: return "boolean";
    }
    return "string";
}

std::optional<ValueType> value_type_from_string(std::string_view text) {
    if (text == "string") return ValueType::String;
    if (text == "integer") return ValueType::Integer;
    if (text == "decimal") return ValueType::Decimal;
    if (text == "boolean") return ValueType::Boolean;
    return std::nullopt;
}

std::string_view to_string(Status status) {
    switch (status) {
        case Status::Specified: return "SPECIFIED";
        case Status::Implemented: return "IMPLEMENTED";
        case Status::Tested: return "TESTED";
        case Status::ScaffoldOnly: return "SCAFFOLD_ONLY";
        case Status::Blocked: return "BLOCKED";
    }
    return "SPECIFIED";
}

std::optional<Status> status_from_string(std::string_view text) {
    if (text == "SPECIFIED") return Status::Specified;
    if (text == "IMPLEMENTED") return Status::Implemented;
    if (text == "TESTED") return Status::Tested;
    if (text == "SCAFFOLD_ONLY") return Status::ScaffoldOnly;
    if (text == "BLOCKED") return Status::Blocked;
    return std::nullopt;
}

bool valid_key(std::string_view key) {
    if (key.empty()) return false;
    bool has_dot = false;
    bool segment_start = true;
    for (char c : key) {
        if (c == '.') {
            if (segment_start) return false;
            has_dot = true;
            segment_start = true;
            continue;
        }
        if (segment_start) {
            if (!(c >= 'A' && c <= 'Z')) return false;
            segment_start = false;
        } else {
            const bool ok = (c >= 'A' && c <= 'Z') || (c >= '0' && c <= '9') || c == '_';
            if (!ok) return false;
        }
    }
    return has_dot && !segment_start;
}

namespace {

std::vector<std::string> split_pipe(std::string_view line) {
    std::vector<std::string> out;
    std::size_t start = 0;
    for (;;) {
        const std::size_t pos = line.find('|', start);
        if (pos == std::string_view::npos) {
            out.emplace_back(line.substr(start));
            break;
        }
        out.emplace_back(line.substr(start, pos - start));
        start = pos + 1;
    }
    return out;
}

std::string trim(const std::string& in) {
    std::size_t b = 0;
    std::size_t e = in.size();
    while (b < e && std::isspace(static_cast<unsigned char>(in[b]))) ++b;
    while (e > b && std::isspace(static_cast<unsigned char>(in[e - 1]))) --e;
    return in.substr(b, e - b);
}

bool parse_double_strict(const std::string& s, double& out) {
    if (s.empty()) return false;
    errno = 0;
    char* end = nullptr;
    const double value = std::strtod(s.c_str(), &end);
    if (errno != 0 || end == s.c_str() || *end != '\0' || !std::isfinite(value)) return false;
    out = value;
    return true;
}

bool parse_int_strict(const std::string& s, long long& out) {
    if (s.empty()) return false;
    long long value = 0;
    const char* begin = s.data();
    const char* end = s.data() + s.size();
    const auto parsed = std::from_chars(begin, end, value);
    if (parsed.ec != std::errc() || parsed.ptr != end) return false;
    out = value;
    return true;
}

std::string validate_reason(const Definition& def, const std::string& value) {
    switch (def.type) {
        case ValueType::String:
            return {};
        case ValueType::Boolean:
            if (value == "true" || value == "false") return {};
            return "boolean must be 'true' or 'false'";
        case ValueType::Integer: {
            long long iv = 0;
            if (!parse_int_strict(value, iv)) return "integer expected";
            const double dv = static_cast<double>(iv);
            if (def.min_value && dv < *def.min_value) return "below minimum";
            if (def.max_value && dv > *def.max_value) return "above maximum";
            return {};
        }
        case ValueType::Decimal: {
            double dv = 0.0;
            if (!parse_double_strict(value, dv)) return "decimal expected";
            if (def.min_value && dv < *def.min_value) return "below minimum";
            if (def.max_value && dv > *def.max_value) return "above maximum";
            return {};
        }
    }
    return {};
}

} // namespace

Registry Registry::from_text(std::string_view text, std::vector<ParseError>& errors) {
    Registry reg;
    std::size_t line_no = 0;
    std::size_t start = 0;
    while (start <= text.size()) {
        const std::size_t nl = text.find('\n', start);
        std::string_view line = (nl == std::string_view::npos) ? text.substr(start) : text.substr(start, nl - start);
        start = (nl == std::string_view::npos) ? text.size() + 1 : nl + 1;
        ++line_no;
        if (!line.empty() && line.back() == '\r') line.remove_suffix(1);
        const std::string trimmed = trim(std::string(line));
        if (trimmed.empty() || trimmed[0] == '#') continue;

        const std::vector<std::string> fields = split_pipe(trimmed);
        if (fields.size() != 9) {
            errors.push_back({line_no,
                "expected 9 pipe-separated fields (key|level|type|default|min|max|category|status|description), got " +
                    std::to_string(fields.size())});
            continue;
        }

        Definition d;
        d.key = trim(fields[0]);
        if (!valid_key(d.key)) {
            errors.push_back({line_no, "invalid key '" + d.key + "'"});
            continue;
        }
        if (reg.defs_.count(d.key)) {
            errors.push_back({line_no, "duplicate key '" + d.key + "'"});
            continue;
        }
        const auto level = level_from_string(trim(fields[1]));
        if (!level) {
            errors.push_back({line_no, "unknown level '" + trim(fields[1]) + "'"});
            continue;
        }
        d.level = *level;
        const auto type = value_type_from_string(trim(fields[2]));
        if (!type) {
            errors.push_back({line_no, "unknown type '" + trim(fields[2]) + "'"});
            continue;
        }
        d.type = *type;
        d.default_value = trim(fields[3]);
        const std::string min_text = trim(fields[4]);
        const std::string max_text = trim(fields[5]);
        if (!min_text.empty()) {
            double m = 0.0;
            if (!parse_double_strict(min_text, m)) {
                errors.push_back({line_no, "invalid min '" + min_text + "'"});
                continue;
            }
            d.min_value = m;
        }
        if (!max_text.empty()) {
            double m = 0.0;
            if (!parse_double_strict(max_text, m)) {
                errors.push_back({line_no, "invalid max '" + max_text + "'"});
                continue;
            }
            d.max_value = m;
        }
        if (d.min_value && d.max_value && *d.min_value > *d.max_value) {
            errors.push_back({line_no, "min is greater than max"});
            continue;
        }
        d.category = trim(fields[6]);
        if (d.category.empty()) {
            errors.push_back({line_no, "missing category"});
            continue;
        }
        const auto status = status_from_string(trim(fields[7]));
        if (!status) {
            errors.push_back({line_no, "unknown status '" + trim(fields[7]) + "'"});
            continue;
        }
        d.status = *status;
        d.description = trim(fields[8]);
        const std::string reason = validate_reason(d, d.default_value);
        if (!reason.empty()) {
            errors.push_back({line_no, "default value for '" + d.key + "': " + reason});
            continue;
        }
        reg.order_.push_back(d);
        reg.defs_.emplace(d.key, d);
    }
    return reg;
}

Registry Registry::from_file(const std::string& path, std::vector<ParseError>& errors) {
    std::ifstream in(path, std::ios::binary);
    if (!in) {
        errors.push_back({0, "cannot open file '" + path + "'"});
        return Registry{};
    }
    std::ostringstream buffer;
    buffer << in.rdbuf();
    return from_text(buffer.str(), errors);
}

bool Registry::contains(std::string_view key) const {
    return defs_.find(std::string(key)) != defs_.end();
}

const Definition* Registry::find(std::string_view key) const {
    const auto it = defs_.find(std::string(key));
    if (it == defs_.end()) return nullptr;
    return &it->second;
}

std::optional<ResolvedValue> Registry::resolve(
    std::string_view key,
    const std::map<Level, std::string>& overrides) const {
    const Definition* def = find(key);
    if (def == nullptr) return std::nullopt;
    const Level order[] = {Level::Personal, Level::Space, Level::Organization, Level::System, Level::Module};
    for (Level level : order) {
        const auto it = overrides.find(level);
        if (it != overrides.end()) {
            if (!validate_reason(*def, it->second).empty()) return std::nullopt;
            return ResolvedValue{std::string(key), it->second, level, false};
        }
    }
    return ResolvedValue{std::string(key), def->default_value, def->level, true};
}

std::string Registry::validate_value(std::string_view key, std::string_view value) const {
    const Definition* def = find(key);
    if (def == nullptr) return "unknown parameter";
    return validate_reason(*def, std::string(value));
}

std::vector<std::string> Registry::keys_at(Level level) const {
    std::vector<std::string> out;
    for (const auto& d : order_) {
        if (d.level == level) out.push_back(d.key);
    }
    std::sort(out.begin(), out.end());
    return out;
}

} // namespace axia::settings
