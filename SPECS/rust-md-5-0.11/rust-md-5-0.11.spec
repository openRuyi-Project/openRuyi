# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Jingwiw <wangjingwei@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global crate_name md-5
%global full_version 0.11.0
%global pkgname md-5-0.11

Name:           rust-md-5-0.11
Version:        0.11.0
Release:        %autorelease
Summary:        MD5 message digest implementation
License:        MIT OR Apache-2.0
URL:            https://github.com/RustCrypto/hashes
#!RemoteAsset:  sha256:69b6441f590336821bb897fb28fc622898ccceb1d6cea3fde5ea86b090c4de98
Source:         https://static.crates.io/crates/%{crate_name}/%{full_version}/download#/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    rustcrates

BuildRequires:  rust-rpm-macros

Provides:       crate(%{pkgname}) = %{version}

Requires:       crate(cfg-if-1/default) >= 1.0.0
Requires:       crate(digest-0.11/default) >= 0.11.0

%description
The md-5 crate implements the MD5 hash function using the RustCrypto digest
interface.

%package     -n %{name}+alloc
Summary:        MD5 hash function - feature "alloc"
Provides:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(digest-0.11/alloc) >= 0.11.0

%description -n %{name}+alloc
This package pulls in the dependencies for the "alloc" feature of the md-5
crate.

%package     -n %{name}+default
Summary:        MD5 hash function - feature "default"
Provides:       crate(%{pkgname}/default) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(%{pkgname}/alloc) = %{version}
Requires:       crate(%{pkgname}/oid) = %{version}

%description -n %{name}+default
This package pulls in the dependencies for the "default" feature of the
md-5 crate.

%package     -n %{name}+oid
Summary:        MD5 hash function - feature "oid"
Provides:       crate(%{pkgname}/oid) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(digest-0.11/oid) >= 0.11.0

%description -n %{name}+oid
This package pulls in the dependencies for the "oid" feature of the md-5
crate.

%package     -n %{name}+zeroize
Summary:        MD5 hash function - feature "zeroize"
Provides:       crate(%{pkgname}/zeroize) = %{version}
Requires:       crate(%{pkgname}) = %{version}
Requires:       crate(digest-0.11/zeroize) >= 0.11.0

%description -n %{name}+zeroize
This package pulls in the dependencies for the "zeroize" feature of the
md-5 crate.

%files
%license LICENSE-APACHE
%license LICENSE-MIT
%{_datadir}/cargo/registry/%{crate_name}-%{version}/

%changelog
%autochangelog
