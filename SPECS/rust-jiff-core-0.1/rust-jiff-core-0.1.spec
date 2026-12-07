# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name jiff-core
%global full_version 0.1.8
%global pkgname jiff-core-0.1

Name:           rust-jiff-core-0.1
Version:        0.1.8
Release:        %autorelease
Summary:        Rust crate "jiff-core"
License:        Unlicense OR MIT
URL:            https://github.com/BurntSushi/jiff/tree/master/crates/jiff-core
#!RemoteAsset:  sha256:e599b80292e597019b8b3e392de3f4bea2959ddfb8c7dff60e035e9e311a2c1b
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/tz-fat) = %{version}

%description
Source code for takopackized Rust crate "jiff-core"

%package     -n %{name}+arbitrary
Summary:        Low level datetime primitives for the Jiff library - feature "arbitrary"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(arbitrary-1/default) >= 1.4.2
Requires:       crate(arbitrary-1/derive) >= 1.4.2
Provides:       crate(%{pkgname}/arbitrary) = %{version}

%description -n %{name}+arbitrary
This metapackage enables feature "arbitrary" for the Rust jiff-core crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+default
Summary:        Low level datetime primitives for the Jiff library - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(%{pkgname}/tz-fat) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust jiff-core crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+defmt
Summary:        Low level datetime primitives for the Jiff library - feature "defmt"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(defmt-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/defmt) = %{version}

%description -n %{name}+defmt
This metapackage enables feature "defmt" for the Rust jiff-core crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+logging
Summary:        Low level datetime primitives for the Jiff library - feature "logging"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(log-0.4) >= 0.4.21
Provides:       crate(%{pkgname}/logging) = %{version}

%description -n %{name}+logging
This metapackage enables feature "logging" for the Rust jiff-core crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Low level datetime primitives for the Jiff library - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(log-0.4/std) >= 0.4.21
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust jiff-core crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
