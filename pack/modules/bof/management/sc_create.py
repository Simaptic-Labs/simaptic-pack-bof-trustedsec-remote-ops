import base64

from empire.server.core.module_context import ModuleContext
from empire.server.core.module_models import ModuleResult
from empire.server.utils.bof_packer import Packer


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        arch = context.params.get("Architecture", "x64")
        bof_ref = context.module.bof.x64 if arch == "x64" else context.module.bof.x86
        bof_data = context.read_source_bytes(bof_ref)
        b64_bof_data = base64.b64encode(bof_data).decode("utf-8")

        packer = Packer()
        packer.addstr(context.params.get("Hostname", ""))
        packer.addstr(context.params.get("ServiceName", ""))
        packer.addstr(context.params.get("BinPath", ""))
        packer.addstr(context.params.get("DisplayName", ""))
        _description_val = context.params.get("Description", "") or ""
        if isinstance(_description_val, str):
            _description_val = _description_val.encode("utf-8")
        packer.addbytes(_description_val)
        packer.addshort(int(context.params.get("ErrorMode", "0") or "0", 0))
        packer.addshort(int(context.params.get("StartMode", "0") or "0", 0))
        packer.addshort(int(context.params.get("ServiceType", "0") or "0", 0))

        output = context.main_menu.modulesv2.format_bof_output(
            bof_data_b64=b64_bof_data,
            hex_data=packer.getbuffer_data(),
            agent_language=context.agent_language,
            obfuscate=context.obfuscate,
        )
        if isinstance(output, ModuleResult):
            return output
        return ModuleResult(data=output)
