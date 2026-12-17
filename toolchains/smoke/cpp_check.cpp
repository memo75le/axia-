#include <iostream>
#include <regex>
#include <string>

int main() {
    const std::string code = "MP01";
    const bool valid = std::regex_match(code, std::regex("^MP[0-9]{2}$"));
    std::cout << "C++: " << code << " engineering-only=" << valid << '\n';
    return valid ? 0 : 1;
}
