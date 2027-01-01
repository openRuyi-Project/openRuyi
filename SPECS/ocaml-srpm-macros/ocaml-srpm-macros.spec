# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Pagerd <zhuxuchang@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           ocaml-srpm-macros
Version:        10
Release:        %autorelease
Summary:        OCaml RPM macros for source package builds
License:        GPL-2.0-or-later
BuildArch:      noarch

Requires:       rpm

%description
This package provides RPM macros for building OCaml packages, including
architecture lists for native compiler, dynamic linking, and profiling support.

%install
mkdir -p %{buildroot}%{_rpmconfigdir}/macros.d
cat > %{buildroot}%{_rpmconfigdir}/macros.d/macros.ocaml-srpm <<'EOF'
# Architectures on which the OCaml native code compiler (ocamlopt) is available.
%ocaml_native_compiler aarch64 ppc64le riscv64 s390x x86_64

# Architectures on which OCaml native dynamic linking (natdynlink) is available.
%ocaml_natdynlink %{ocaml_native_compiler}

# Architectures on which OCaml native profiling is available.
%ocaml_native_profiling %{ocaml_native_compiler}

# Standard OCaml library directory.
%_ocamldir %{_libdir}/ocaml
EOF

%files
%{_rpmconfigdir}/macros.d/macros.ocaml-srpm

%changelog
%autochangelog
