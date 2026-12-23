import base64
from pathlib import Path

from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.bof_packer import Packer


class Module:
    """shspawnas is x64-only; ShellcodeFile is read from the operator's
    filesystem and shipped as raw bytes (upstream BOF parses it with
    BeaconDataExtract(&len))."""

    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        bof_data = context.read_source_bytes(context.module.bof.x64)
        b64_bof_data = base64.b64encode(bof_data).decode("utf-8")

        packer = Packer()
        packer.addWstr(context.params.get("Domain", ""))
        packer.addWstr(context.params.get("UserName", ""))
        packer.addWstr(context.params.get("Password", ""))

        shellcode_path = context.params.get("ShellcodeFile", "") or ""
        if shellcode_path:
            shellcode = Path(shellcode_path).read_bytes()
        else:
            shellcode = b""
        packer.addbytes(shellcode)

        output = context.main_menu.modulesv2.format_bof_output(
            bof_data_b64=b64_bof_data,
            hex_data=packer.getbuffer_data(),
            beacon_language=context.beacon_language,
            obfuscate=context.obfuscate,
        )
        if isinstance(output, ModuleResult):
            return output
        return ModuleResult(data=output)
