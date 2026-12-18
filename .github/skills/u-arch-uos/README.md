# U-ARCH / UOS Skills

Catalogue versionné des skills pour les 20 plateformes atomiques indépendantes.

## Invariants

- 20 plateformes exactement;
- aucune UI/frontend/API publique en phase 1;
- aucune dépendance inter-plateformes;
- aucune horloge globale ou consensus global;
- idempotence, backpressure and DLQ;
- schémas versionnés and audit local.

## Plateformes

1. `platform-01-identite`
2. `platform-02-secrets`
3. `platform-03-configuration`
4. `platform-04-schemas`
5. `platform-05-politiques`
6. `platform-06-stockage`
7. `platform-07-index-recherche`
8. `platform-08-audit`
9. `platform-09-synchronisation`
10. `platform-10-ordonnanceur`
11. `platform-11-runtime-calcul`
12. `platform-12-workflow`
13. `platform-13-regles-metier`
14. `platform-14-bus-evenements`
15. `platform-15-file-messages`
16. `platform-16-notifications`
17. `platform-17-quotas`
18. `platform-18-facturation-interne`
19. `platform-19-sante`
20. `platform-20-metriques`

## Skills

| Skill | Lot | Description |
|---|---|---|
| `generate-atomic-hyperscale-platforms` | core | Génère 20 plateformes atomiques hyperscale sans UI ni API publique. |
| `u-arch-atomic-universe-platforms` | core | Génère 20 plateformes atomiques à l’échelle univers. |
| `u-arch-indep-atomic-universe-platforms` | core | Génère 20 plateformes strictement indépendantes. |
| `u-arch-chantier-internet` | core | Conçoit la fondation réseau Phase 1 des 20 plateformes. |
| `u-arch-internet-tree` | core | Produit l’arborescence de 27 000 feuilles atomiques. |
| `u-arch-code-chantier` | core | Produit le code réel du chantier internet. |
| `u-arch-master` | core | Méga-skill maître du projet U-ARCH. |
| `uos-master` | core | Méga-skill maître du projet UOS. |
| `uos-algorithms` | core | Catalogue maître des 71 algorithmes UOS. |
| `uos-api-catalog` | core | Catalogue de 67 000 chemins API UOS. |
| `uos-ultimate` | core | Méga-skill ultime consolidant U-ARCH and UOS. |
| `uos-syscall-format` | a-specification | Format exact des 8 000 syscalls — YAML, Rust, JSON Schema, 16 000 tests |
| `uos-api-path-format` | a-specification | Format exact des 67 000 chemins API — YAML versionné, contrats, erreurs and tests |
| `uos-uarch-leaf-format` | a-specification | Format exact des 27 000 feuilles U-ARCH — spec, invariants, impl, tests and benchmarks |
| `uos-subsystems-400` | a-specification | 20 tables de 400 syscalls — 8 000 syscalls nommés |
| `uos-200-drivers` | a-specification | Catalogue de 200 drivers — 30 implémentations réelles phase 1 |
| `uos-5-abi-tables` | a-specification | 5 tables ABI — Linux, POSIX, WASI, RTOS and UOS-native |
| `uos-12-chaos-scenarios` | a-specification | 12 scénarios chaos — partition, latence, perte and crash |
| `uos-22-derived-skills` | a-specification | Production des 22 skills dérivés — Index complet and SKILL.md |
| `uos-40-new-skills` | a-specification | Production des 40 nouveaux skills — Index complet and SKILL.md |
| `uos-30-master-critical` | a-specification | Documents critiques du méga-skill — 30 spécifications techniques |
| `uos-kernel-spec` | b-derived | Spécification microkernel complète — Architecture, boot, IPC, IRQ and proofs |
| `uos-capabilities-formal` | b-derived | Modèle formel des capacités — Coq, Lean, réf. monitor and extraction Rust |
| `uos-ipc-formal` | b-derived | Preuves formelles IPC — TLA+, livraision, deadlock, starvation and DLQ |
| `uos-scheduler-rt-formal` | b-derived | Scheduler EDF temps réel — Lean and TLA+ |
| `uos-memory-model` | b-derived | Modèle mémoire formel — SC, TSO, ARM weak and RISC-V |
| `uos-drivers-framework` | b-derived | Framework drivers userspace — Driver trait, lifecycle and IOMMU |
| `uos-fs-content-addressed` | b-derived | Filesystem content-addressed — BLAKE3, CoW, snapshots and rollback |
| `uos-net-local-first` | b-derived | Stack réseau local-first — Zero-copy, firewall and QUIC |
| `uos-wasm-sandbox` | b-derived | Runtime WASM capacitaire — Validation, bounds and capability injection |
| `uos-abi-personalities` | b-derived | Personnalités ABI — Linux, POSIX, WASI and RTOS |
| `uos-hypervisor` | b-derived | Hyperviseur Type-1 intégré — VM, vCPU, IOMMU and isolation |
| `uos-rt-strict` | b-derived | Temps réel strict — WCET, EDF, budgets and overrun |
| `uos-measured-boot` | b-derived | Measured boot — TPM, PCR, attestation and TOFU |
| `uos-ab-update` | b-derived | Mise à jour A/B — Bascule atomique, signature and rollback |
| `uos-recovery` | b-derived | Recovery composant — Circuit breaker, health and restart |
| `uos-config` | b-derived | Configuration au boot — JSON Schema, layered config and rollback |
| `uos-observability-solo` | b-derived | Observabilité locale — Logs, traces and metrics sans UI |
| `uos-tests-harness` | b-derived | Harness de tests déterministes — Replay, fuzz and chaos |
| `uos-threat-model` | b-derived | Threat model STRIDE — 20 sous-systèmes and mitigations |
| `uos-supply-chain` | b-derived | Supply chain sécurisée — SLSA, cosign, SBOM and provenance |
| `uos-hardening` | b-derived | Hardening système — CIS, secure boot and mitigations |
| `uos-onboarding` | b-derived | Onboarding développeur — Boot QEMU en 10 minutes |
| `uos-syscall-table` | c-new | Table complète des syscalls — 20 sous-systèmes × 400 |
| `uos-abi-stability` | c-new | Stabilité ABI — Semver and dépréciation |
| `uos-driver-model` | c-new | Modèle de driver — Trait, manifeste and lifecycle |
| `uos-hardware-discovery` | c-new | Découverte matériel — ACPI, DT, PCI and USB |
| `uos-smp-bringup` | c-new | SMP bring-up — x86, ARM and RISC-V |
| `uos-iommu` | c-new | IOMMU — SMMU, VT-d, AMD-Vi and DMA isolation |
| `uos-emulator` | c-new | Émulation — QEMU ARM64, x86 and RISC-V |
| `uos-reference-hardware` | c-new | Hardware de référence — RPi 5, Framework 13 and RISC-V |
| `uos-cross-compile` | c-new | Cross-compilation — Toolchains Nix épinglées |
| `uos-init` | c-new | Init userspace — Boot sans shell ou TTY interactif |
| `uos-entropy` | c-new | Entropie boot — RDRAND, RNDR, TPM and CSPRNG |
| `uos-crashdump` | c-new | Crash dump — ELF, PMEM, BLAKE3 and ldb |
| `uos-debug` | c-new | Interface debug — GDB série and kdb |
| `uos-trace-format` | c-new | Format UTB v1 — Traces binaires per-CPU |
| `uos-log-format` | c-new | Logs JSON Lines — Horloges, trace IDs and rotation |
| `uos-numa` | c-new | Support NUMA — SRAT, SLIT and affinité |
| `uos-biglittle` | c-new | Big.LITTLE — Capacity and migration |
| `uos-power-mgmt` | c-new | Power management — C/P states, suspend and idle |
| `uos-thermal` | c-new | Gestion thermique — Throttling and alerting |
| `uos-hotplug` | c-new | Hotplug CPU/mémoire — Offline, add and remove |
| `uos-signals` | c-new | Modèle signaux — Messages IPC au lieu de pointeurs |
| `uos-time` | c-new | API temps — Monotonic, wall and HLC |
| `uos-fuzz-corpus` | c-new | Corpus fuzzing — OSS-Fuzz, cargo-fuzz and AFL++ |
| `uos-chaos-catalog` | c-new | Catalogue chaos — 12 scénarios exécutables |
| `uos-benchmark-method` | c-new | Méthode benchmark — Warmup, measure, cooldown and regression |
| `uos-coverage-report` | c-new | Rapport couverture — Unit, contrat and intégration |
| `uos-versioning` | c-new | Négociation de versions — Feature bits and downgrade |
| `uos-rollback-protection` | c-new | Protection anti-rollback — Compteur monotonic et TPM |
| `uos-attestation-proto` | c-new | Protocole attestation — Quote, nonce and signature |
| `uos-key-ceremony` | c-new | Key ceremony — Air-gap, custodians and Shamir |
| `uos-ca-hierarchy` | c-new | Hiérarchie CA — Root, intermediate and leaf |
| `uos-compat-matrix` | c-new | Matrice compatibilité — CPU and features |
| `uos-deprecation` | c-new | Politique dépréciation — 2 releases annonce, 3 retrait |
| `uos-lts` | c-new | Politique LTS — 3 ans plus 1 an sécurité |
| `uos-upgrade-path` | c-new | Chemin upgrade — Préflight, migration and rollback |
| `uos-roadmap` | c-new | Roadmap publique — Jalons trimestriels |
| `uos-release-cadence` | c-new | Cadence de release — Semver and LTS |
| `uos-branching` | c-new | Stratégie branches — Trunk-based and release branches |
| `uos-license-governance` | c-new | Licence and gouvernance — Apache 2.0, DCO and CoC |
