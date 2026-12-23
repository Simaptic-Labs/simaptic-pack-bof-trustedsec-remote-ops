import base64
import struct

from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.bof_packer import Packer


class Module:
    """lastpass takes (int pid_count, bytes pid_array) — see entry.c. We split
    the user's comma-separated PID list into int32s and pack as raw bytes."""

    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        arch = context.params.get("Architecture", "x64")
        bof_ref = (
            context.module.bof.x64 if arch == "x64" else context.module.bof.x86
        )
        bof_data = context.read_source_bytes(bof_ref)
        b64_bof_data = base64.b64encode(bof_data).decode("utf-8")

        pid_text = context.params.get("Pids", "") or ""
        pids = [int(p) for p in (p.strip() for p in pid_text.split(",")) if p]
        pid_bytes = b"".join(struct.pack(">I", pid) for pid in pids)

        packer = Packer()
        packer.addint(len(pids))
        packer.addbytes(pid_bytes)

        output = context.main_menu.modulesv2.format_bof_output(
            bof_data_b64=b64_bof_data,
            hex_data=packer.getbuffer_data(),
            beacon_language=context.beacon_language,
            obfuscate=context.obfuscate,
        )
        if isinstance(output, ModuleResult):
            return output
        return ModuleResult(data=output)
