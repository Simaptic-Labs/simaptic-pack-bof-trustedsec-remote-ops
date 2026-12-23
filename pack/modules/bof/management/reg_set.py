import base64
import struct

from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.bof_packer import Packer

_HIVES = {
    "HKCR": 0,
    "HKCU": 1,
    "HKLM": 2,
    "HKU":  3,
    "HKCC": 5,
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
        value_type = int(context.params.get("ValueType", "1") or "1")
        packer.addint(value_type)
        data_str = context.params.get("Data", "") or ""
        if value_type in (1, 2):
            packer.addstr(data_str)
        elif value_type in (4, 11):
            packer.addbytes(struct.pack("<I", int(data_str)))
        else:
            if isinstance(data_str, str):
                data_str = data_str.encode("utf-8")
            packer.addbytes(data_str)

        output = context.main_menu.modulesv2.format_bof_output(
            bof_data_b64=b64_bof_data,
            hex_data=packer.getbuffer_data(),
            beacon_language=context.beacon_language,
            obfuscate=context.obfuscate,
        )
        if isinstance(output, ModuleResult):
            return output
        return ModuleResult(data=output)
