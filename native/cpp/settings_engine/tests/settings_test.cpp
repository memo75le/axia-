#include "axia/settings.hpp"

#include <cstdlib>
#include <iostream>
#include <map>
#include <string>
#include <vector>

using namespace axia::settings;

namespace {

int failures = 0;

void expect(bool condition, const std::string& label) {
    if (!condition) {
        ++failures;
        std::cerr << "FAIL: " << label << '\n';
    }
}

const char* kSample =
    "# MP01 sample\n"
    "MP01.CFG.OUTBOUND_TIMEOUT_MS|module|integer|30000|100|120000|CFG|SPECIFIED|Timeout sortant en millisecondes\n"
    "MP01.LIMIT.MAX_DAILY_AMOUNT|organization|decimal|1000|0|100000|LIMIT|SPECIFIED|Plafond journalier par compte\n"
    "MP01.CFG.FEATURE_WALLET|module|boolean|false|||CFG|SPECIFIED|Active le portefeuille sandbox\n"
    "MP01.CFG.CURRENCY|personal|string|XAF||||CFG|SPECIFIED|Devise de affichage\n";

void test_valid_key() {
    expect(valid_key("MP01.CFG.OUTBOUND_TIMEOUT_MS"), "valid key");
    expect(valid_key("A.B"), "two-segment key");
    expect(!valid_key("mp01.cfg.X"), "lowercase refused");
    expect(!valid_key("MP01..CFG"), "empty segment refused");
    expect(!valid_key(".MP01"), "leading dot refused");
    expect(!valid_key("SINGLE"), "no dot refused");
    expect(!valid_key("MP01.CFG."), "trailing dot refused");
    expect(!valid_key("MP01.CFG-X"), "dash refused");
}

void test_parse_ok() {
    std::vector<ParseError> errors;
    const Registry reg = Registry::from_text(kSample, errors);
    expect(errors.empty(), "sample parses with no errors");
    expect(reg.size() == 4, "four parameters loaded");
    const Definition* d = reg.find("MP01.CFG.OUTBOUND_TIMEOUT_MS");
    expect(d != nullptr, "definition found");
    expect(d->type == ValueType::Integer, "integer type");
    expect(d->level == Level::Module, "module level");
    expect(d->min_value.has_value() && *d->min_value == 100.0, "min parsed");
    expect(d->max_value.has_value() && *d->max_value == 120000.0, "max parsed");
    expect(d->status == Status::Specified, "status parsed");
    expect(reg.keys_at(Level::Personal).size() == 1, "personal level counted");
    expect(reg.keys_at(Level::Organization).size() == 1, "organization level counted");
}

void test_parse_errors() {
    std::vector<ParseError> errors;
    // 1: unknown level; 2: valid X; 3: duplicate X; 4: boolean "yes"; 5: default above max;
    // 6: wrong number of fields; 7: min greater than max; 8: valid OK.
    const char* bad =
        "MP01.CFG.X|unknown|integer|1|||CFG|SPECIFIED|niveau inconnu\n"
        "MP01.CFG.X|module|integer|1|||CFG|SPECIFIED|clé X valide\n"
        "MP01.CFG.X|module|integer|1|||CFG|SPECIFIED|clé X en double\n"
        "MP01.CFG.Z|module|boolean|yes|||CFG|SPECIFIED|booléen invalide\n"
        "MP01.CFG.R|module|integer|200|0|100|CFG|SPECIFIED|hors plage\n"
        "NOT_A_LINE\n"
        "MP01.CFG.M|module|integer|5|10|1|CFG|SPECIFIED|min supérieur à max\n"
        "MP01.CFG.OK|module|string|value|||CFG|SPECIFIED|clé valide\n";
    const Registry reg = Registry::from_text(bad, errors);
    expect(reg.size() == 2, "only X and OK accepted, got " + std::to_string(reg.size()));
    expect(errors.size() == 6, "six errors reported, got " + std::to_string(errors.size()));
    if (errors.size() == 6) {
        expect(errors[0].line == 1, "first error on line 1");
        expect(errors[1].line == 3, "duplicate key error on line 3");
        expect(errors[2].line == 4, "boolean error on line 4");
        expect(errors[3].line == 6, "field count error on line 6 (range error on line 5 is a default above max)");
        expect(errors[4].line == 6, "seventh line: min>max");
        expect(errors[5].line == 7, "seventh line: min>max");
    }
}

void test_resolve_precedence() {
    std::vector<ParseError> errors;
    const Registry reg = Registry::from_text(kSample, errors);
    expect(errors.empty(), "resolve sample parses");

    const auto def = reg.resolve("MP01.CFG.OUTBOUND_TIMEOUT_MS", {});
    expect(def.has_value() && def->value == "30000" && def->is_default, "default value");

    const auto org = reg.resolve("MP01.CFG.OUTBOUND_TIMEOUT_MS", {{Level::Organization, "60000"}});
    expect(org.has_value() && org->value == "60000" && org->source_level == Level::Organization, "organization override");

    const auto both = reg.resolve("MP01.CFG.OUTBOUND_TIMEOUT_MS",
                                  {{Level::Organization, "60000"}, {Level::Personal, "45000"}});
    expect(both.has_value() && both->value == "45000" && both->source_level == Level::Personal,
           "personal wins over organization");

    const auto invalid = reg.resolve("MP01.CFG.OUTBOUND_TIMEOUT_MS", {{Level::Personal, "999999"}});
    expect(!invalid.has_value(), "out-of-range override refused");

    const auto unknown = reg.resolve("MP01.DOES.NOT_EXIST", {});
    expect(!unknown.has_value(), "unknown key refused");

    const auto decimal = reg.resolve("MP01.LIMIT.MAX_DAILY_AMOUNT", {{Level::Space, "500.5"}});
    expect(decimal.has_value() && decimal->value == "500.5", "decimal override accepted");
}

void test_validate_value() {
    std::vector<ParseError> errors;
    const Registry reg = Registry::from_text(kSample, errors);
    expect(reg.validate_value("MP01.CFG.OUTBOUND_TIMEOUT_MS", "100").empty(), "min boundary accepted");
    expect(!reg.validate_value("MP01.CFG.OUTBOUND_TIMEOUT_MS", "99").empty(), "below min refused");
    expect(!reg.validate_value("MP01.CFG.OUTBOUND_TIMEOUT_MS", "abc").empty(), "non-integer refused");
    expect(reg.validate_value("MP01.CFG.FEATURE_WALLET", "true").empty(), "boolean true accepted");
    expect(!reg.validate_value("MP01.CFG.FEATURE_WALLET", "1").empty(), "boolean 1 refused");
    expect(reg.validate_value("MP01.LANG.SUPPORTED", "fr").empty(), "string any accepted");
    expect(!reg.validate_value("UNKNOWN.KEY", "x").empty(), "unknown parameter refused");
}

void test_deterministic_order() {
    std::vector<ParseError> errors;
    const Registry reg = Registry::from_text(kSample, errors);
    const auto keys = reg.keys_at(Level::Module);
    expect(keys.size() == 2, "two module keys");
    expect(keys[0] == "MP01.CFG.FEATURE_WALLET" && keys[1] == "MP01.CFG.OUTBOUND_TIMEOUT_MS", "sorted keys");
}

} // namespace

int main() {
    test_valid_key();
    test_parse_ok();
    test_parse_errors();
    test_resolve_precedence();
    test_validate_value();
    test_deterministic_order();
    if (failures == 0) std::cout << "axia_settings_test: all tests passed\n";
    return failures == 0 ? 0 : 1;
}
