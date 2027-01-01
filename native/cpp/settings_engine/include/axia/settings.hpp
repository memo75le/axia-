#pragma once

#include <cstddef>
#include <cstdint>
#include <map>
#include <optional>
#include <string>
#include <string_view>
#include <vector>

namespace axia::settings {

// The five parameter levels published by AXIA (docs/NAVIGATION-SETTINGS.md).
enum class Level { Personal, Space, Organization, System, Module };
enum class ValueType { String, Integer, Decimal, Boolean };
enum class Status { Specified, Implemented, Tested, ScaffoldOnly, Blocked };

std::string_view to_string(Level level);
std::optional<Level> level_from_string(std::string_view text);

std::string_view to_string(ValueType type);
std::optional<ValueType> value_type_from_string(std::string_view text);

std::string_view to_string(Status status);
std::optional<Status> status_from_string(std::string_view text);

struct Definition {
    std::string key;
    Level level = Level::Module;
    ValueType type = ValueType::String;
    std::string default_value;
    std::optional<double> min_value;
    std::optional<double> max_value;
    std::string category;
    Status status = Status::Specified;
    std::string description;
};

struct ParseError {
    std::size_t line = 0; // 1-based line number in the .def file; 0 for file-level errors
    std::string message;
};

struct ResolvedValue {
    std::string key;
    std::string value;
    Level source_level = Level::Module;
    bool is_default = true;
};

// A UPPER_CASE dotted key: segments start with a letter, then letters, digits or underscores.
bool valid_key(std::string_view key);

// Read-only registry of parameter definitions. Safe to copy and to read concurrently.
class Registry {
public:
    // Parses the text of a .def file (pipe-separated lines, see native/cpp/README.md).
    // Never throws; errors are appended to `errors` with their 1-based line number.
    static Registry from_text(std::string_view text, std::vector<ParseError>& errors);
    static Registry from_file(const std::string& path, std::vector<ParseError>& errors);

    std::size_t size() const noexcept { return order_.size(); }
    bool contains(std::string_view key) const;
    const Definition* find(std::string_view key) const;
    const std::vector<Definition>& definitions() const noexcept { return order_; }

    // Effective value: the most specific override wins
    // (Personal > Space > Organization > System > Module), otherwise the default.
    // Returns nullopt for an unknown key or an override that fails validation.
    std::optional<ResolvedValue> resolve(
        std::string_view key,
        const std::map<Level, std::string>& overrides) const;

    // Empty string when the value is valid for the parameter; otherwise a short reason.
    std::string validate_value(std::string_view key, std::string_view value) const;

    // Sorted list of parameter keys at one level.
    std::vector<std::string> keys_at(Level level) const;

private:
    std::map<std::string, Definition> defs_;
    std::vector<Definition> order_;
};

} // namespace axia::settings
