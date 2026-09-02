## INSTALL
On the monitoring client:
```sh
REPO=/path/to/repo
ln -s $REPO/backuppc /usr/lib/check_mk_agent/plugins/backuppc
```

On the monitoring server:
```sh
REPO=/path/to/repo
SITE=cvast
ln -s $REPO/agent_based /opt/omd/sites/$SITE/local/lib/python3/cmk_addons/plugins/backuppc/agent_based
```
