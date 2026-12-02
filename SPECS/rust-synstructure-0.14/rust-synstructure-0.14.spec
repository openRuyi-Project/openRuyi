# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name synstructure
%global full_version 0.14.0
%global pkgname synstructure-0.14

Name:           rust-synstructure-0.14
Version:        0.14.0
Release:        %autorelease
Summary:        Rust crate "synstructure"
License:        MIT
URL:            https://github.com/mystor/synstructure
#!RemoteAsset:  sha256:901704edd0dfe137f1987838ee4f259e4e063c31371bdb423f7ae38ec6f77f02
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(proc-macro2-1) >= 1.0.60
Requires:       crate(quote-1) >= 1.0.0
Requires:       crate(syn-3/clone-impls) >= 3.0.0
Requires:       crate(syn-3/derive) >= 3.0.0
Requires:       crate(syn-3/extra-traits) >= 3.0.0
Requires:       crate(syn-3/parsing) >= 3.0.0
Requires:       crate(syn-3/printing) >= 3.0.0
Requires:       crate(syn-3/visit) >= 3.0.0

Provides:       crate(%{pkgname}) = %{version}

%description
Source code for takopackized Rust crate "synstructure"

%package     -n %{name}+proc-macro
Summary:        Helper methods and macros for custom derives - feature "proc-macro" and 1 more
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(proc-macro2-1/proc-macro) >= 1.0.60
Requires:       crate(quote-1/proc-macro) >= 1.0.0
Requires:       crate(syn-3/clone-impls) >= 3.0.0
Requires:       crate(syn-3/derive) >= 3.0.0
Requires:       crate(syn-3/extra-traits) >= 3.0.0
Requires:       crate(syn-3/parsing) >= 3.0.0
Requires:       crate(syn-3/printing) >= 3.0.0
Requires:       crate(syn-3/proc-macro) >= 3.0.0
Requires:       crate(syn-3/visit) >= 3.0.0
Provides:       crate(%{pkgname}/default) = %{version}
Provides:       crate(%{pkgname}/proc-macro) = %{version}

%description -n %{name}+proc-macro
This metapackage enables feature "proc-macro" for the Rust synstructure crate, by pulling in any additional dependencies needed by that feature.

Additionally, this package also provides the "default" feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
