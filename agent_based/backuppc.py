#!/usr/bin/env python3

from cmk.agent_based.v2 import AgentSection, DiscoveryResult, CheckPlugin, Service, Result, State, Metric, check_levels

def parse_backuppc(string_table):
    parsed = {}
    for pc, ageBackup, ageFullBackup, sizeFullBackup in string_table:
        parsed[pc] = {
            'ageBackup': int(ageBackup),
            'ageFullBackup': int(ageFullBackup),
            'sizeFullBackup': int(sizeFullBackup),
        }

    return parsed

def discover_backuppc(section) -> DiscoveryResult:
    for pc in section:
        yield Service(item=pc)

def check_backuppc(item, section):
    entry = section[item]

    yield Metric('ageFullBackup', entry['ageFullBackup'])
    yield Metric('sizeFullBackup', entry['sizeFullBackup'])
    yield Result(
        state=State.OK,
        summary="Last successful backup {:.1f} hours ago".format(entry['ageBackup'] / 3600.0)
    )
    yield from check_levels(
      entry['ageBackup'],
      levels_upper = ("fixed", (129600, 259200)),
      metric_name = "ageBackup",
      label = "Age of last backup",
      notice_only = True,
      render_func = lambda v: "%.1fh" % (v / 3600) if v < 86400 else "%dd %.1fh" % (v / 86400, (v % 86400 / 3600))
    )

agent_section_backuppc = AgentSection(
    name = "backuppc",
    parse_function = parse_backuppc,
)

check_plugin_backuppc = CheckPlugin(
    name = "backuppc",
    sections = ["backuppc"],
    service_name = "BackupPC %s",
    discovery_function = discover_backuppc,
    check_function = check_backuppc,
)
