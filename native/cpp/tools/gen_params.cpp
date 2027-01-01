// axia-gen-params — génère un gabarit de définitions de paramètres pour une plateforme.
// Toutes les entrées générées sont marquées SCAFFOLD_ONLY et [À FOURNIR] : aucune valeur
// métier n'est inventée. Le résultat est relu par le moteur pour vérifier sa validité.

#include "axia/settings.hpp"

#include <cstdlib>
#include <fstream>
#include <iostream>
#include <sstream>
#include <string>
#include <vector>

using namespace axia::settings;

namespace {

void print_usage() {
    std::cout << "Usage: axia-gen-params --platform MPxx --count N [--out file.def] [--category PREFIX]\n"
              << "  --platform   code de plateforme (MP01..MP20)\n"
              << "  --count      nombre de paramètres à générer (ex. 86000)\n"
              << "  --out        fichier de sortie (défaut : stdout)\n"
              << "  --category   préfixe de catégorie (défaut : GEN)\n";
}

bool valid_platform(const std::string& code) {
    if (code.size() != 4) return false;
    if (code[0] != 'M' || code[1] != 'P') return false;
    return code[2] >= '0' && code[2] <= '9' && code[3] >= '0' && code[3] <= '9';
}

bool parse_count(const std::string& text, std::size_t& out) {
    if (text.empty()) return false;
    std::size_t value = 0;
    for (char c : text) {
        if (c < '0' || c > '9') return false;
        const std::size_t digit = static_cast<std::size_t>(c - '0');
        if (value > (100000000ULL - digit) / 10) return false;
        value = value * 10 + digit;
    }
    out = value;
    return true;
}

std::string padded(std::size_t n, int width) {
    std::string s = std::to_string(n);
    while (static_cast<int>(s.size()) < width) s.insert(s.begin(), '0');
    return s;
}

} // namespace

int main(int argc, char** argv) {
    std::string platform;
    std::string out_path;
    std::string category = "GEN";
    std::size_t count = 0;
    bool have_count = false;

    for (int i = 1; i < argc; ++i) {
        const std::string arg = argv[i];
        if (arg == "--platform" && i + 1 < argc) platform = argv[++i];
        else if (arg == "--count" && i + 1 < argc) {
            if (!parse_count(argv[++i], count)) {
                std::cerr << "error: --count must be a positive integer\n";
                return 2;
            }
            have_count = true;
        } else if (arg == "--out" && i + 1 < argc) out_path = argv[++i];
        else if (arg == "--category" && i + 1 < argc) category = argv[++i];
        else {
            print_usage();
            return 2;
        }
    }

    if (!valid_platform(platform) || !have_count || count == 0) {
        print_usage();
        return 2;
    }

    std::ostringstream buffer;
    buffer << "# AXIA — gabarit de paramètres pour " << platform << " (" << count
           << " entrées)\n"
           << "# Généré par axia-gen-params. Toutes les entrées sont SCAFFOLD_ONLY et [À FOURNIR] :\n"
           << "# aucune valeur métier, aucun tarif, aucune limite réelle n'est inventé.\n"
           << "# Format : key|level|type|default|min|max|category|status|description\n";

    // 5 niveaux répartis de façon déterministe, types variés, valeurs neutres.
    const char* levels[] = {"module", "system", "organization", "space", "personal"};
    const std::size_t width = std::to_string(count).size();
    for (std::size_t i = 0; i < count; ++i) {
        const std::string key = platform + "." + category + ".P" + padded(i, static_cast<int>(width));
        const char* level = levels[i % 5];
        const std::string description = "[À FOURNIR] paramètre " + padded(i, static_cast<int>(width)) +
                                        " — définition à confirmer par le propriétaire";
        switch (i % 4) {
            case 0:
                buffer << key << "|" << level << "|integer|0|0|2147483647|" << category
                       << "|SCAFFOLD_ONLY|" << description << '\n';
                break;
            case 1:
                buffer << key << "|" << level << "|decimal|0.0|0|1000000|" << category
                       << "|SCAFFOLD_ONLY|" << description << '\n';
                break;
            case 2:
                buffer << key << "|" << level << "|boolean|false|||" << category
                       << "|SCAFFOLD_ONLY|" << description << '\n';
                break;
            default:
                buffer << key << "|" << level << "|string||||" << category
                       << "|SCAFFOLD_ONLY|" << description << '\n';
                break;
        }
    }

    const std::string content = buffer.str();

    // Relire avec le moteur pour garantir que le gabarit est valide.
    std::vector<ParseError> errors;
    const Registry check = Registry::from_text(content, errors);
    if (!errors.empty() || check.size() != count) {
        std::cerr << "error: generated registry invalid (" << errors.size() << " errors, "
                  << check.size() << " loaded)\n";
        for (const auto& e : errors) {
            std::cerr << "  line " << e.line << ": " << e.message << '\n';
        }
        return 1;
    }

    if (out_path.empty()) {
        std::cout << content;
    } else {
        std::ofstream out(out_path, std::ios::binary);
        if (!out) {
            std::cerr << "error: cannot write '" << out_path << "'\n";
            return 1;
        }
        out << content;
    }
    std::cerr << "OK: " << count << " parameter definitions generated for " << platform << '\n';
    return 0;
}
