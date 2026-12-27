# Build all TrustedSec CS-Remote-OPs-BOF modules.
# Requires: x86_64-w64-mingw32-gcc, i686-w64-mingw32-gcc (MinGW-w64)
#
# Upstream: https://github.com/trustedsec/CS-Remote-OPs-BOF
# Each src/Remote/<tool>/ has its own Makefile from upstream; this top-level
# driver iterates them and places the .o output where Empire expects it
# (pack/module_source/bof/<category>/<tool>/).

OUTBASE := pack/module_source/bof

# Category maps: which BOFs belong under each pack/module_source/bof/<category>/.
MANAGEMENT := \
	sc_create sc_config sc_start sc_stop sc_delete sc_description sc_failure \
	schtasksrun schtasksstop schtasksdelete \
	reg_set reg_save reg_delete \
	adduser disableuser enableuser setuserpass unexpireuser addusertogroup \
	shutdown get_priv stayawake suspendresume ProcessDestroy ProcessListHandles

PERSISTENCE := ghost_task schtaskscreate

CREDENTIALS := \
	chromeKey slack_cookie slackKey lastpass office_tokens get_azure_token \
	global_unprotect procdump ask_mfa

PRIVESC := make_token_cert adcs_request adcs_request_on_behalf

LATERAL_MOVEMENT := shspawnas

# Modules that declare no x86 build. Its .o is dropped, because the registry
# refuses a compiled file that no module declares.
X64_ONLY := shspawnas

ALL_TOOLS := $(MANAGEMENT) $(PERSISTENCE) $(CREDENTIALS) $(PRIVESC) $(LATERAL_MOVEMENT)

.PHONY: all clean list $(ALL_TOOLS)

all: $(ALL_TOOLS)
	@echo "Done. $(words $(ALL_TOOLS)) tools built."

# One target per tool. The recipe builds .o files in src/Remote/<tool>/ and
# moves them to pack/module_source/bof/<category>/<tool>/.
define build_rule
$(1):
	@echo "Building $(1) → $$(OUTBASE)/$(2)/$(1)"
	@$$(MAKE) -C src/Remote/$(1) all 2>&1 | sed 's/^/  /'
	$(if $(filter $(1),$(X64_ONLY)),@rm -f src/Remote/$(1)/$(1).x86.o)
	@mkdir -p $$(OUTBASE)/$(2)/$(1)
	@mv src/Remote/$(1)/$(1)*.o $$(OUTBASE)/$(2)/$(1)/ 2>/dev/null
endef

$(foreach t,$(MANAGEMENT),$(eval $(call build_rule,$(t),management)))
$(foreach t,$(PERSISTENCE),$(eval $(call build_rule,$(t),persistence)))
$(foreach t,$(CREDENTIALS),$(eval $(call build_rule,$(t),credentials)))
$(foreach t,$(PRIVESC),$(eval $(call build_rule,$(t),privesc)))
$(foreach t,$(LATERAL_MOVEMENT),$(eval $(call build_rule,$(t),lateral_movement)))

clean:
	@for tool in $(ALL_TOOLS); do \
		rm -f src/Remote/$$tool/*.o; \
	done
	@find $(OUTBASE) -name '*.o' -delete 2>/dev/null || true
	@echo "Cleaned."

list:
	@for tool in $(ALL_TOOLS); do echo $$tool; done
