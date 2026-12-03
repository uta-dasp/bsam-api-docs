# `sheff_modules/first_party/bsam_sheff_interface/fortran_wrappers/wrapfsheff_license.f90`

Language: Fortran. Build classification: **BSAM-specific SHEFF interoperability source**.

SHA-256: `04f705ea6d307bc0126080d6738f039d22fdabc94118b6a07a79bf4947250754`.

[Source API index](README.md) · [Evidence and scope](../appendices/evidence-and-scope.md)

These are implementation interfaces. Linking the static library requires the matching compiler, module files and dependencies; the input-deck reference describes the supported end-user interface. Descriptions marked **inferred** interpret a symbol name; **unresolved** means the source does not establish a reliable prose meaning. No physical meaning is invented for undeclared arguments.

## Types, bindings and declarations

Declarations record type names, visibility, generic overloads, bindings or header prototypes. Follow the concrete implementation entries below for argument declarations.

| Line | Declaration |
|---|---|
| 17 | `interface` |

## Fortran interface declarations

These declare external callable contracts, including C interoperability. They are declarations, not additional implementation definitions.

### `check_license` at line 19

```fortran
subroutine check_license(bsam20_version_number)                 bind(C, name="SHE_license_check_license")
```

| Argument | Declaration | Intent |
|---|---|---|
| `bsam20_version_number` | `real(C_DOUBLE), value, intent(IN) :: bsam20_version_number` | `IN` |

No procedure definitions were found in this file. It supplies data/type declarations, external prototypes, or build support.
