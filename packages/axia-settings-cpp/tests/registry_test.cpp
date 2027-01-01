#include "axia_settings/registry.hpp"
#include <filesystem>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
using namespace axia::settings;
void require(bool condition,const std::string& message){if(!condition)throw std::runtime_error(message);}
int main(){
 const auto root=std::filesystem::temp_directory_path()/"axia-settings-test";
 std::filesystem::create_directories(root);
 const auto source=root/"params.def";
 {std::ofstream o(source);o<<"key\ttype\tdefault\tcountry\tlanguage\tvisibility\tcategory\tstatus\tdescription\tenum_values\n";o<<"ui.theme\tenum\tdark\t*\t*\tpublic\tui\tTESTED\tTheme\tdark,light\n";o<<"billing.enabled\tboolean\tfalse\t*\t*\tinternal\tbilling\tSPECIFIED\tBilling gate\t\n";}
 auto r=Registry::load_tsv(source);require(r.definitions().size()==2,"definition count");
 Context c{"MP01","SYS23","ORG1","WS1","USER1","CG","fr"};
 std::vector<Override> os{{"ui.theme","ORG1","*","*","light",Scope::organization},{"ui.theme","USER1","CG","fr","dark",Scope::personnel}};
 require(r.resolve("ui.theme",c,os).value()=="dark","personnel override precedence");
 require(r.resolve("billing.enabled",c,{}).value()=="false","default resolution");
 require(!r.resolve("missing.key",c,{}).has_value(),"unknown key");
 r.compile_binary(root/"params.bin");
 std::ifstream b(root/"params.bin",std::ios::binary);char magic[8]{};b.read(magic,8);
 require(std::string(magic,8)=="AXIASET1","binary magic");
 require(valid_value(r.definitions()[0],"light"),"valid enum");
 require(!valid_value(r.definitions()[0],"blue"),"invalid enum");
 {std::ofstream o(root/"duplicate.def");o<<"key\ttype\tdefault\tcountry\tlanguage\tvisibility\tcategory\tstatus\tdescription\tenum_values\n";o<<"x.theme\tstring\tdark\t*\t*\tpublic\tui\tSPECIFIED\tfirst\t\n";o<<"x.theme\tstring\tlight\t*\t*\tpublic\tui\tSPECIFIED\tsecond\t\n";}
 bool rejected=false;try{(void)Registry::load_tsv(root/"duplicate.def");}catch(const std::runtime_error&){rejected=true;}
 require(rejected,"duplicate keys rejected");
 std::filesystem::remove_all(root);std::cout<<"AXIA settings tests passed\n";
}
