# Final-binary network syscall audit

Binary: `/tmp/bloodmail-final-e03cbf7`  
Source commit: `e03cbf74eb025825128cb612a4b0562be00c6714`  
SHA256: `876347c5426f2587e2b1f3218855e489009a44385f91b15eee0ac4219eb0fb4e`

Command shape: launch for 8 seconds under `strace -f -e trace=connect,sendto,recvfrom` with a deterministic 100-thread fixture and isolated `BLOODMAIL_CONFIG`/`BLOODMAIL_STATE`. The timeout exit `124` is expected because the native application remains running until externally stopped.

Observed:

- `AF_INET` socket address occurrences: 0
- `AF_INET6` socket address occurrences: 0
- `AF_UNIX` socket address occurrences: 11

Interpretation: no IPv4 or IPv6 endpoint connection was attempted. The observed `AF_UNIX` traffic is local Linux desktop/X11 and failed local `nscd` lookup plumbing from the graphical runtime, not public network I/O. Raw trace: `strace-final-network-syscalls.log`.
