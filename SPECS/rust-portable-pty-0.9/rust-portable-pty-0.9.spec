# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name portable-pty
%global full_version 0.9.0
%global pkgname portable-pty-0.9

Name:           rust-portable-pty-0.9
Version:        0.9.0
Release:        %autorelease
Summary:        Rust crate "portable-pty"
License:        MIT
URL:            https://github.com/wezterm/wezterm
#!RemoteAsset:  sha256:b4a596a2b3d2752d94f51fac2d4a96737b8705dddd311a32b9af47211f08671e
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Requires:       crate(anyhow-1/default) >= 1.0.0
Requires:       crate(bitflags-1/default) >= 1.3.0
Requires:       crate(downcast-rs-1/default) >= 1.0.0
Requires:       crate(filedescriptor-0.8/default) >= 0.8.3
Requires:       crate(lazy-static-1/default) >= 1.4.0
Requires:       crate(libc-0.2/default) >= 0.2.0
Requires:       crate(log-0.4/default) >= 0.4.0
Requires:       crate(nix-0.28/default) >= 0.28.0
Requires:       crate(nix-0.28/fs) >= 0.28.0
Requires:       crate(nix-0.28/term) >= 0.28.0
Requires:       crate(serial2-0.2/default) >= 0.2.0
Requires:       crate(shared-library-0.1/default) >= 0.1.0
Requires:       crate(shell-words-1/default) >= 1.1.0
Requires:       crate(winapi-0.3/consoleapi) >= 0.3.0
Requires:       crate(winapi-0.3/default) >= 0.3.0
Requires:       crate(winapi-0.3/fileapi) >= 0.3.0
Requires:       crate(winapi-0.3/handleapi) >= 0.3.0
Requires:       crate(winapi-0.3/namedpipeapi) >= 0.3.0
Requires:       crate(winapi-0.3/synchapi) >= 0.3.0
Requires:       crate(winapi-0.3/winuser) >= 0.3.0
Requires:       crate(winreg-0.10/default) >= 0.10.0

Provides:       crate(%{pkgname}) = %{version}
Provides:       crate(%{pkgname}/default) = %{version}

%description
Source code for takopackized Rust crate "portable-pty"

%package     -n %{name}+serde
Summary:        Cross platform pty interface - feature "serde"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde) = %{version}

%description -n %{name}+serde
This metapackage enables feature "serde" for the Rust portable-pty crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde-derive
Summary:        Cross platform pty interface - feature "serde_derive"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(serde-derive-1/default) >= 1.0.0
Provides:       crate(%{pkgname}/serde-derive) = %{version}

%description -n %{name}+serde-derive
This metapackage enables feature "serde_derive" for the Rust portable-pty crate, by pulling in any additional dependencies needed by that feature.

%package     -n %{name}+serde-support
Summary:        Cross platform pty interface - feature "serde_support"
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/serde) = %{version}
Requires:       crate(%{pkgname}/serde-derive) = %{version}
Provides:       crate(%{pkgname}/serde-support) = %{version}

%description -n %{name}+serde-support
This metapackage enables feature "serde_support" for the Rust portable-pty crate, by pulling in any additional dependencies needed by that feature.

%files
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
