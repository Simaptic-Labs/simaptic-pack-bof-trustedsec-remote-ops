import base64

from simaptic.server.core.module_context import ModuleContext
from simaptic.server.core.module_models import ModuleResult
from simaptic.server.utils.bof_packer import Packer


class Module:
    """ghost_task takes a leading arglen (int) before its 9 string args — see
    ParseArguments in src/Remote/ghost_task/ghost_task.c. We pack them manually
    rather than using a format_string."""

    _STRING_ARGS = [
        "ComputerName",
        "Operation",
        "TaskName",
        "Program",
        "Argument",
        "UserName",
        "ScheduleType",
        "Time",
        "Day",
    ]

    @staticmethod
    def generate(context: ModuleContext) -> ModuleResult:
        arch = context.params.get("Architecture", "x64")
        bof_ref = (
            context.module.bof.x64 if arch == "x64" else context.module.bof.x86
        )
        bof_data = context.read_source_bytes(bof_ref)
        b64_bof_data = base64.b64encode(bof_data).decode("utf-8")

        packer = Packer()
        day = context.params.get("Day", "") or ""
        arglen = len(Module._STRING_ARGS) + 1 if day else len(Module._STRING_ARGS)
        packer.addint(arglen)
        for arg_name in Module._STRING_ARGS:
            packer.addstr(context.params.get(arg_name, ""))

        output = context.main_menu.modulesv2.format_bof_output(
            bof_data_b64=b64_bof_data,
            hex_data=packer.getbuffer_data(),
            beacon_language=context.beacon_language,
            obfuscate=context.obfuscate,
        )
        if isinstance(output, ModuleResult):
            return output
        return ModuleResult(data=output)
