#pragma once
#include <filesystem>
#include <optional>
#include <string>
#include <vector>
namespace axia::settings {
enum class Scope { platform, system, organization, workspace, personnel };
struct Definition { std::string key,type,default_value,country,language,visibility,category,status,description,enum_values; };
struct Override { std::string key,scope_id,country,language,value; Scope scope{Scope::platform}; };
struct Context { std::string platform_id,system_id,organization_id,workspace_id,personnel_id,country,language; };
class Registry {
 public:
  static Registry load_tsv(const std::filesystem::path& path);
  [[nodiscard]] const std::vector<Definition>& definitions() const noexcept { return definitions_; }
  [[nodiscard]] std::optional<std::string> resolve(const std::string& key,const Context& context,const std::vector<Override>& overrides) const;
  void compile_binary(const std::filesystem::path& output) const;
 private: std::vector<Definition> definitions_;
};
[[nodiscard]] bool valid_value(const Definition& definition,const std::string& value);
}
