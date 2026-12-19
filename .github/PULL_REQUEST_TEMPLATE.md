## Summary

- **Target Subsystem**:
- **Verification**:

## Compliance Checklist

- [ ] **DCO 1.1 Signed-off**: Every commit includes a valid `Signed-off-by:` trailer (`git commit -s`).
- [ ] **Zero Proprietary Blobs**: No `.so`, `.ko`, `.img`, `.erofs`, `.hap`, `.apk`, `.ta`, `.bin`, `.fw`, `.dtb`, `.dtbo`, `.aml`, `.ttf`, `.otf`, or `.sdf` files added (except the formally registered `PaeoniaOS/uniodeck` rebuildable `protocol/vectors/*.bin` golden vectors & 4 app PNG icons allowlist in `LEGAL.md`).
- [ ] **Zero Device PII & Private Keys**: No SN/IMEI/MAC, private keys, or personal `/home/<user>/` workstation paths.
- [ ] **License Boundary Respected**: `Apache-2.0` / `MIT` userland vs `GPL-2.0-only` kernel boundary (`Linux-syscall-note`) and SPDX headers verified.
