#include "axia/settings.hpp"

#include <iostream>
#include <map>
#include <string>
#include <vector>

using namespace axia::settings;

namespace {

void print_usage() {
    std::cout
        << "axia-settings — registre de paramètres AXIA (lecture seule)\n\n"
        << "Usage:\n"
        << "  axia-settings validate <file.def>\n"
        << "  axia-settings stats <file.def>\n"
        << "  axia-settings resolve <file.def> <KEY> [level=value ...]\n"
        << "  axia-settings list <file.def> [personal|space|organization|system|module]\n";
}

std::map<Level, std::string> parse_overrides(int argc, char** argv, int from, bool& ok) {
    std::map<Level, std::string> overrides;
    ok = true;
    for (int i = from; i < argc; ++i) {
        const std::string arg = argv[i];
        const std::size_t eq = arg.find('=');
        if (eq == std::string::npos) {
            std::cerr << "error: override '" << arg << "' is not level=value\n";
            ok = false;
            return overrides;
        }
        const auto level = level_from_string(arg.substr(0, eq));
        if (!level) {
            std::cerr << "error: unknown level '" << arg.substr(0, eq) << "'\n";
            ok = false;
            return overrides;
        }
        overrides[*level] = arg.substr(eq + 1);
    }
    return overrides;
}

} // namespace

int main(int argc, char** argv) {
    if (argc < 3) {
        print_usage();
        return 2;
    }
    const std::string command = argv[1];
    const std::string path = argv[2];
    std::vector<ParseError> errors;
    const Registry registry = Registry::from_file(path, errors);
    if (!errors.empty()) {
        for (const auto& e : errors) {
            if (e.line == 0) std::cerr << "error: " << e.message << '\n';
            else std::cerr << "error: line " << e.line << ": " << e.message << '\n';
        }
        return 1;
    }

    if (command == "validate") {
        std::cout << "OK: " << registry.size() << " parameter definitions\n";
        return 0;
    }

    if (command == "stats") {
        std::cout << "parameters: " << registry.size() << '\n';
        for (Level level : {Level::Personal, Level::Space, Level::Organization, Level::System, Level::Module}) {
            std::cout << "  " << to_string(level) << ": " << registry.keys_at(level).size() << '\n';
        }
        std::size_t blocked = 0;
        for (const auto& d : registry.definitions()) {
            if (d.status == Status::Blocked) ++blocked;
        }
        std::cout << "blocked: " << blocked << '\n';
        return 0;
    }

    if (command == "list") {
        std::vector<std::string> keys;
        if (argc >= 4) {
            const auto level = level_from_string(argv[3]);
            if (!level) {
                std::cerr << "error: unknown level '" << argv[3] << "'\n";
                return 2;
            }
            keys = registry.keys_at(*level);
        } else {
            for (const auto& d : registry.definitions()) keys.push_back(d.key);
        }
        for (const auto& k : keys) std::cout << k << '\n';
        return 0;
    }

    if (command == "resolve") {
        if (argc < 4) {
            print_usage();
            return 2;
        }
        bool ok = true;
        const auto overrides = parse_overrides(argc, argv, 4, ok);
        if (!ok) return 2;
        const auto resolved = registry.resolve(argv[3], overrides);
        if (!resolved) {
            std::cerr << "error: no valid value for '" << argv[3] << "'\n";
            return 1;
        }
        std::cout << resolved->key << "=" << resolved->value << " (level: " << to_string(resolved->source_level)
                  << (resolved->is_default ? ", default" : ", override") << ")\n";
        return 0;
    }

    print_usage();
    return 2;
}
