import base64

from empire.server.core.module_context import ModuleContext
from empire.server.core.module_models import ModuleResult
from empire.server.utils.bof_packer import Packer

_HIVES = {
    "HKCR": -2147483648,  # 0x80000000 as signed int32
    "HKCU": -2147483647,  # 0x80000001
    "HKLM": -2147483646,  # 0x80000002
    "HKU":  -2147483645,  # 0x80000003
    "HKCC": -2147483643,  # 0x80000005
}

class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        arch = context.params.get("Architecture", "x64")
        bof_ref = context.module.bof.x64 if arch == "x64" else context.module.bof.x86
        bof_data = context.read_source_bytes(bof_ref)
        b64_bof_data = base64.b64encode(bof_data).decode("utf-8")

        packer = Packer()
        packer.addstr(context.params.get("Hostname", ""))
        packer.addint(_HIVES[context.params.get("Hive", "HKLM").upper()])
        packer.addstr(context.params.get("Path", ""))
        packer.addstr(context.params.get("ValueName", ""))
        packer.addint(int(context.params.get("ValueType", "0") or "0"))
        _data_val = context.params.get("Data", "") or ""
        if isinstance(_data_val, str):
            _data_val = _data_val.encode("utf-8")
        packer.addbytes(_data_val)

        output = context.main_menu.modulesv2.format_bof_output(
            bof_data_b64=b64_bof_data,
            hex_data=packer.getbuffer_data(),
            agent_language=context.agent_language,
            obfuscate=context.obfuscate,
        )
        if isinstance(output, ModuleResult):
            return output
        return ModuleResult(data=output)
