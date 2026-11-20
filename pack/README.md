# bof-trustedsec-remote-ops

TrustedSec Remote Operations BOFs

## Modules

### management

| Module | Description |
|---|---|
| `processdestroy` | Close one or all open handles in a target process. |
| `processlisthandles` | List all open handles in a target process via NtQuerySystemInformation + NtDuplicateObject. |
| `adduser` | Add a new local or domain user account on the target machine via NetUserAdd. |
| `addusertogroup` | Add a user to a local or domain group via NetLocalGroupAddMembers. |
| `disableuser` | Disable a user account on a local or remote machine via NetUserSetInfo. |
| `enableuser` | Enable (and unlock) a user account on a local or remote machine via NetUserSetInfo. |
| `get_priv` | Activate a token privilege on the current beacon's process token. |
| `reg_delete` | Delete a Windows registry value, or a whole key, on a local or remote machine. |
| `reg_save` | Save a registry hive subtree to a file on disk on the local machine. |
| `reg_set` | Create or set a Windows registry key/value on a local or remote machine. |
| `sc_config` | Reconfigure an existing Windows service on a local or remote machine. |
| `sc_create` | Create a new Windows service on a local or remote machine. |
| `sc_delete` | Delete an existing Windows service on a local or remote machine. |
| `sc_description` | Modify the description field of an existing Windows service. |
| `sc_failure` | Configure the recovery actions for a Windows service. |
| `sc_start` | Start an existing Windows service on a local or remote machine. |
| `sc_stop` | Stop a running Windows service on a local or remote machine. |
| `schtasksdelete` | Delete a scheduled task by name via the Task Scheduler COM interface. |
| `schtasksrun` | Start a scheduled task by name via the Task Scheduler COM interface. |
| `schtasksstop` | Stop a running scheduled task by name via the Task Scheduler COM interface. |
| `setuserpass` | Set a user's password on a local or remote machine via NetUserSetInfo. |
| `shutdown` | Shut down or reboot a local or remote computer. |
| `stayawake` | Keep the system awake via SetThreadExecutionState. |
| `suspendresume` | Suspend or resume all threads of a target process. |
| `unexpireuser` | Set a user account to never expire on a local or remote machine. |

### persistence

| Module | Description |
|---|---|
| `ghost_task` | Create a hidden scheduled task that does not appear in `schtasks /query` or the Task Scheduler MMC. |
| `schtaskscreate` | Create a new scheduled task from an XML task definition via the Task Scheduler COM interface. |

### credentials

| Module | Description |
|---|---|
| `ask_mfa` | Display a fake Microsoft Authenticator approval dialog as a social-engineering lure. |
| `chromekey` | Decrypt a base64-encoded Chrome encrypted key using DPAPI. |
| `get_azure_token` | Attempt an OAuth authorization-code grant against Azure using the user's saved logins. |
| `global_unprotect` | Locate and decrypt Palo Alto GlobalProtect VPN configuration files. |
| `lastpass` | Scan the memory of specified Chrome/Brave processes for LastPass vault passwords. |
| `office_tokens` | Collect Office JWT tokens from a running Office process by scanning process memory. |
| `procdump` | Create a full process memory minidump via MiniDumpWriteDump. |
| `slackkey` | Harvest Slack keys from Local State via DPAPI. |
| `slack_cookie` | Collect the Slack authentication cookie from a running Slack desktop process. |

### privesc

| Module | Description |
|---|---|
| `adcs_request` | Request an AD CS enrollment certificate from a certificate authority. |
| `adcs_request_on_behalf` | Request an AD CS enrollment certificate on behalf of another user (ESC3). |
| `make_token_cert` | Impersonate a user via Kerberos TGT from a client-auth PFX certificate. |

### lateral_movement

| Module | Description |
|---|---|
| `shspawnas` | Spawn a new process as another user and optionally inject shellcode. |
