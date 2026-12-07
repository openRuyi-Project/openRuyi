# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name console
%global full_version 0.16.7
%global pkgname console-0.16

Name:           rust-console-0.16
Version:        0.16.7
Release:        %autorelease
Summary:        Rust crate "console"
License:        MIT
URL:            https://github.com/console-rs/console
#!RemoteAsset:  sha256:c6d7d7104419e9f286686dbf55e39bcd6671b36c3e3d65eab354be7941b0d03e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(encode-unicode-1/default) >= 1.0.0
Requires:       crate(windows-link-0.2/default) >= 0.2.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/alloc) = %{version}
Provides:       crate(%{pkgname}/ansi-parsing) = %{version}
Provides:       crate(%{pkgname}/windows-console-colors) = %{version}

%description
Source code for takopackized Rust crate "console"

%package     -n %{name}+default
Summary:        Terminal and console abstraction for Rust - feature "default"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/ansi-parsing) = %{version}
Requires:       crate(%{pkgname}/std) = %{version}
Requires:       crate(%{pkgname}/unicode-width) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description -n %{name}+default
This metapackage enables feature "default" for the Rust console crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+std
Summary:        Terminal and console abstraction for Rust - feature "std"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(libc-0.2/default) >= 0.2.99
Provides:       crate(%{pkgname}/std) = %{version}

%description -n %{name}+std
This metapackage enables feature "std" for the Rust console crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+unicode-width
Summary:        Terminal and console abstraction for Rust - feature "unicode-width"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(unicode-width-0.2/default) >= 0.2.0
Provides:       crate(%{pkgname}/unicode-width) = %{version}

%description -n %{name}+unicode-width
This metapackage enables feature "unicode-width" for the Rust console crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
