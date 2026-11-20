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
        packer.addstr(context.params.get("ClientId", ""))
        packer.addstr(context.params.get("Scope", ""))
        packer.addint(int(context.params.get("Browser", "0") or "0"))
        packer.addstr(context.params.get("LoginHint", ""))
        _browserpath_val = context.params.get("BrowserPath", "") or ""
        if isinstance(_browserpath_val, str):
            _browserpath_val = _browserpath_val.encode("utf-8")
        packer.addbytes(_browserpath_val)

        output = context.main_menu.modulesv2.format_bof_output(
            bof_data_b64=b64_bof_data,
            hex_data=packer.getbuffer_data(),
            agent_language=context.agent_language,
            obfuscate=context.obfuscate,
        )
        if isinstance(output, ModuleResult):
            return output
        return ModuleResult(data=output)
