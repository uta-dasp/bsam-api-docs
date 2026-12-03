# `source/libbsam/mises.f90`

Language: Fortran. Build classification: **active solver/library source**.

SHA-256: `25eccf49ab500648418c65f9ac2c6f561bede78b47ba489985b8d9d589db71bb`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Procedures

| Procedure | Scope | Location |
|---|---|---|
| [mises](#routine-mises-6) | `external` | 6 |

<a id="routine-mises-6"></a>
## `mises`

Source: `source/libbsam/mises.f90:6` through line 180. Scope: `external`. Kind: subroutine.

```fortran
subroutine mises(mat_idx,eps123, sig123_init,cmat123_plas,epsp,eqvp)
```

**Purpose (source comment):** Mises (J2) plasticity with isotropic and kinematic hardening

| Argument | Declaration / type | Intent | Shape | Optional / default | Meaning and evidence |
|---|---|---|---|---|---|
| `mat_idx` | `integer, intent(in) :: mat_idx` | `in` | `scalar / see type` | required / not marked OPTIONAL | incoming material id |
| `eps123` | `real(8), intent(in) :: eps123(6)` | `in` | `(6)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `sig123_init` | `real(8), intent(inout) :: sig123_init(6)` | `inout` | `(6)` | required / not marked OPTIONAL | Meaning not documented; declaration and calling context are the available evidence. |
| `cmat123_plas` | `real(8), intent(inout) :: cmat123_plas(6,6)` | `inout` | `(6,6)` | required / not marked OPTIONAL | input as cmat123_init, output as cmat123_dam after applying fiber damage |
| `epsp` | `real(8),intent(inout) :: epsp(6)` | `inout` | `(6)` | required / not marked OPTIONAL | plastic strain and equivalent plastic strain |
| `eqvp` | `real(8),intent(inout) :: eqvp` | `inout` | `scalar / see type` | required / not marked OPTIONAL | plastic strain and equivalent plastic strain |

Direct `USE` dependencies: `fe_module`, `file_io_m`, `material_m`, `omp_lib`, `process_m`.
