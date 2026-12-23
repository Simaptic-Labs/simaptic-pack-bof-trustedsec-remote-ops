import base64

from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.bof_packer import Packer


class Module:
    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        arch = context.params.get("Architecture", "x64")
        bof_ref = context.module.bof.x64 if arch == "x64" else context.module.bof.x86
        bof_data = context.read_source_bytes(bof_ref)
        b64_bof_data = base64.b64encode(bof_data).decode("utf-8")

        packer = Packer()
        packer.addWstr(context.params.get("Hostname", ""))
        packer.addWstr(context.params.get("UserName", ""))
        packer.addWstr(context.params.get("Password", ""))
        packer.addWstr(context.params.get("TaskPath", ""))
        packer.addWstr(context.params.get("XmlText", ""))
        packer.addint(int(context.params.get("LogonMode", "0") or "0"))
        packer.addint(int(context.params.get("Force", "0") or "0"))

        output = context.main_menu.modulesv2.format_bof_output(
            bof_data_b64=b64_bof_data,
            hex_data=packer.getbuffer_data(),
            beacon_language=context.beacon_language,
            obfuscate=context.obfuscate,
        )
        if isinstance(output, ModuleResult):
            return output
        return ModuleResult(data=output)
